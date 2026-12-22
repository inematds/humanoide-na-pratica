#!/usr/bin/env python3
"""Humanoide na Prática: contas de um dia de trabalho com robô humanoide.

  humanoide.py dia      quantas baterias e quanta pausa um dia de trabalho pede
  humanoide.py conta    alugar ou comprar, em quantos dias a compra empata
  humanoide.py treino   quanto custa ensinar uma tarefa e por quanto cobrar
  humanoide.py aceite   lê as tentativas gravadas e diz se a tarefa passou
  humanoide.py ruido    lê as medições do celular e separa o robô do ambiente
  humanoide.py fatos    mostra os fatos com fonte e data (--tema bateria)

Só biblioteca padrão do Python 3.8 ou mais novo. Nada sai do seu computador.
Saída 0 = certo · 1 = reprovado no aceite · 2 = erro de entrada.
"""
import argparse
import csv
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


class Erro(Exception):
    pass


def br(v, casas=2):
    """1234.5 -> 1.234,50"""
    return f"{v:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def hm(minutos):
    m = int(round(minutos))
    return f"{m // 60} h {m % 60:02d} min" if m >= 60 else f"{m} min"


def positivo(nome, v, zero=False):
    if not math.isfinite(v) or v < 0 or (v == 0 and not zero):
        raise Erro(f"{nome} precisa ser um número {'maior ou igual a' if zero else 'maior que'} zero")
    return v


# ---------------------------------------------------------------- dia
def dia(horas, uso, recarga, troca=5.0, carregadores=1, no_robo=False):
    """Simula o dia de trabalho.

    no_robo=True: a bateria fica no robô e ele para enquanto carrega.
    no_robo=False: troca de bateria; devolve o menor número de baterias em que o robô nunca espera carga.
    """
    positivo("horas", horas), positivo("uso", uso), positivo("recarga", recarga, True), positivo("troca", troca, True)
    if carregadores < 1:
        raise Erro("carregadores precisa ser 1 ou mais")
    total = horas * 60
    if no_robo:
        t = util = 0.0
        paradas = 0
        while t < total - 1e-9:
            u = min(uso, total - t)
            util += u
            t += u
            if t < total - 1e-9:
                paradas += 1
                t += recarga
        return dict(baterias=1, paradas=paradas, util=util, parado=total - util, total=total, espera=0.0)
    for n in range(1, 1000):
        r = _roda(total, uso, recarga, troca, carregadores, n)
        if r["espera"] < 1e-9:
            return r
    raise Erro("não achei um rodízio sem espera: aumente os carregadores")


def _roda(total, uso, recarga, troca, carregadores, n):
    prontas = [0.0] * n                  # instante em que cada bateria fica carregada
    livres = [0.0] * carregadores        # instante em que cada carregador fica livre
    prontas.pop(0)
    t = util = espera = 0.0
    paradas = 0
    while True:
        u = min(uso, total - t)
        util += u
        t += u
        if t >= total - 1e-9:
            break
        paradas += 1
        # a bateria gasta vai para o primeiro carregador livre
        i = min(range(carregadores), key=lambda k: livres[k])
        fim = max(t, livres[i]) + recarga
        livres[i] = fim
        prontas.append(fim)
        prontas.sort()
        prox = prontas.pop(0)
        if prox > t:
            falta = min(prox, total) - t
            espera += falta
            t += falta
        t = min(total, t + troca)
        if t >= total - 1e-9:
            break
    return dict(baterias=n, paradas=paradas, util=util, parado=total - util, total=total, espera=espera)


def limite_recarga(horas, uso, recarga, troca, carregadores, baterias):
    """Maior recarga, em minutos inteiros, em que esse número de baterias ainda evita espera."""
    m = int(recarga)
    while m < horas * 60 and _roda(horas * 60, uso, m + 1, troca, carregadores, baterias)["espera"] < 1e-9:
        m += 1
    return m


# ---------------------------------------------------------------- conta
def conta(diaria, compra, operador=0.0, reserva=0.0, dias=None):
    """Compra x aluguel. diaria já inclui operador; quem compra paga operador por dia e uma
    reserva anual para conserto, em % do preço de compra."""
    positivo("diaria", diaria), positivo("compra", compra)
    positivo("operador", operador, True), positivo("reserva", reserva, True)
    anual = compra * reserva / 100
    sobra = diaria - operador
    r = dict(anual=anual, sobra=sobra)
    # empate dentro do primeiro ano: compra + reserva de um ano = dias x (diaria - operador)
    r["empate"] = math.ceil((compra + anual) / sobra - 1e-9) if sobra > 0 else None
    if dias:
        positivo("dias", dias)
        r["alugar"] = diaria * dias
        r["comprar"] = compra + anual + operador * dias
    return r


# ---------------------------------------------------------------- treino
def treino(demos, minutos, perda, hora, robo_dia, computador, prova=20, horas_dia=6.0, ajuste=0.0, margem=0.0, rodadas=1):
    positivo("demos", demos), positivo("minutos", minutos), positivo("perda", perda, True)
    positivo("hora", hora, True), positivo("robo-dia", robo_dia, True), positivo("computador", computador, True)
    positivo("prova", prova, True), positivo("horas-dia", horas_dia), positivo("ajuste", ajuste, True)
    positivo("margem", margem, True), positivo("rodadas", rodadas)
    if perda >= 100:
        raise Erro("perda precisa ser menor que 100")
    if margem >= 100:
        raise Erro("margem precisa ser menor que 100: ela é a parte do preço que fica com você")
    gravar = math.ceil(demos / (1 - perda / 100) - 1e-9)
    por_rodada = (gravar + prova) * minutos / 60 + ajuste
    horas = por_rodada * rodadas
    dias = math.ceil(horas / horas_dia - 1e-9)
    custo = horas * hora + dias * robo_dia + computador * rodadas
    return dict(gravar=gravar, horas=horas, dias=dias, pessoa=horas * hora, robo=dias * robo_dia,
                computador=computador * rodadas, custo=custo, preco=custo / (1 - margem / 100))


# ---------------------------------------------------------------- aceite
def piso(acertos, n, z=1.6448536269514722):
    """Limite inferior de Wilson, unilateral a 95 %."""
    if n == 0:
        return 0.0
    p = acertos / n
    c = p + z * z / (2 * n)
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (c - m) / (1 + z * z / n))


SIM = {"sim", "s", "1", "ok", "acertou"}
NAO = {"nao", "não", "n", "0", "falhou"}


def sim_nao(v, onde):
    v = (v or "").strip().lower()
    if v in SIM:
        return True
    if v in NAO:
        return False
    raise Erro(f"{onde}: escreva sim ou não (veio {v!r})")


def ler(caminho, colunas):
    try:
        with open(caminho, encoding="utf-8-sig", newline="") as f:
            r = csv.DictReader(f)
            falta = [c for c in colunas if c not in (r.fieldnames or [])]
            if falta:
                raise Erro(f"{caminho}: falta a coluna {', '.join(falta)}")
            linhas = list(r)
    except (OSError, UnicodeDecodeError) as e:
        raise Erro(f"não consegui ler {caminho}: {e}")
    if not linhas:
        raise Erro(f"{caminho}: nenhuma linha")
    return linhas


def numero(v, onde):
    try:
        x = float((v or "").strip().replace(",", "."))
    except ValueError:
        raise Erro(f"{onde}: esperava um número (veio {v!r})")
    if not math.isfinite(x):
        raise Erro(f"{onde}: esperava um número (veio {v!r})")
    return x


def aceite(linhas, meta, minimo=20):
    """Uma tentativa só conta como acerto se terminou certa E sem ajuda humana."""
    if not 0 < meta < 100:
        raise Erro("meta precisa ficar entre 0 e 100")
    if minimo < 1:
        raise Erro("minimo precisa ser 1 ou mais")
    certas = sozinho = 0
    tempos = []
    for i, l in enumerate(linhas, 2):
        ok, ajuda = sim_nao(l["acertou"], f"linha {i}, acertou"), sim_nao(l["ajuda"], f"linha {i}, ajuda")
        certas += ok
        sozinho += ok and not ajuda
        s = numero(l["segundos"], f"linha {i}, segundos")
        positivo(f"linha {i}, segundos", s)
        tempos.append(s)
    n = len(linhas)
    taxa = 100 * sozinho / n
    motivos = []
    if n < minimo:
        motivos.append(f"só {n} tentativas; o combinado é {minimo}")
    if taxa < meta - 1e-9:
        motivos.append(f"acertou sozinho {br(taxa, 0)}% e a meta é {br(meta, 0)}%")
    tempos.sort()
    meio = tempos[n // 2] if n % 2 else (tempos[n // 2 - 1] + tempos[n // 2]) / 2
    return dict(n=n, certas=certas, sozinho=sozinho, taxa=taxa, piso=100 * piso(sozinho, n), tempo=meio, motivos=motivos)


# ---------------------------------------------------------------- ruido
def media_db(vals):
    """Som se soma em energia: média de 40 e 60 dB é 57, não 50."""
    return 10 * math.log10(sum(10 ** (v / 10) for v in vals) / len(vals))


def ruido(linhas):
    grupos = {}
    for i, l in enumerate(linhas, 2):
        d = numero(l["db"], f"linha {i}, db")
        if not 0 <= d <= 140:
            raise Erro(f"linha {i}: {d} dB está fora de 0 a 140")
        nome = (l["situacao"] or "").strip().lower()
        if not nome:
            raise Erro(f"linha {i}: situacao vazia")
        grupos.setdefault(nome, []).append(d)
    if "ambiente" not in grupos:
        raise Erro("falta a situação 'ambiente' (medição com o robô desligado)")
    fundo = media_db(grupos["ambiente"])
    saida = []
    for nome, vals in grupos.items():
        if nome == "ambiente":
            continue
        m = media_db(vals)
        dif = m - fundo
        # abaixo de 3 dB de diferença não dá para separar o robô do ambiente
        so = 10 * math.log10(10 ** (m / 10) - 10 ** (fundo / 10)) if dif >= 3 else None
        saida.append((nome, len(vals), m, dif, so))
    return fundo, saida


# ---------------------------------------------------------------- linha de comando
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("dia", help="baterias e pausas")
    a.add_argument("--horas", type=float, default=8, help="horas do dia de trabalho")
    a.add_argument("--uso", type=float, default=120, help="minutos por carga (G1: 120)")
    a.add_argument("--recarga", type=float, default=108, help="minutos para carregar (108 é o mínimo teórico do carregador do G1; meça o seu)")
    a.add_argument("--troca", type=float, default=5, help="minutos para trocar a bateria")
    a.add_argument("--carregadores", type=int, default=1)
    a.add_argument("--no-robo", action="store_true", help="o robô para e carrega sozinho (NEO, Digit)")
    a = s.add_parser("conta", help="alugar ou comprar")
    a.add_argument("--diaria", type=float, required=True, help="aluguel por dia, com operador")
    a.add_argument("--compra", type=float, required=True)
    a.add_argument("--operador", type=float, default=0, help="custo do seu operador por dia, se comprar")
    a.add_argument("--reserva", type=float, default=0, help="reserva anual para conserto, em %% da compra (você define)")
    a.add_argument("--dias", type=int, help="dias de uso por ano")
    a = s.add_parser("treino", help="custo e preço de ensinar uma tarefa")
    a.add_argument("--demos", type=int, default=100, help="demonstrações boas que você quer ter")
    a.add_argument("--minutos", type=float, default=3, help="minutos por demonstração, com arrumação da cena")
    a.add_argument("--perda", type=float, default=20, help="%% de demonstrações descartadas")
    a.add_argument("--prova", type=int, default=20, help="tentativas da prova final")
    a.add_argument("--hora", type=float, required=True, help="custo da hora de quem opera")
    a.add_argument("--robo-dia", type=float, default=0, help="custo do robô por dia")
    a.add_argument("--computador", type=float, default=0, help="custo do treino no computador, por rodada")
    a.add_argument("--ajuste", type=float, default=0, help="horas extras de preparação por rodada")
    a.add_argument("--rodadas", type=int, default=1, help="quantas vezes repetir gravar, treinar e provar")
    a.add_argument("--horas-dia", type=float, default=6, help="horas úteis com o robô por dia")
    a.add_argument("--margem", type=float, default=0, help="parte do preço que fica com você, em %% (50 = metade)")
    a = s.add_parser("aceite", help="a tarefa passou?")
    a.add_argument("arquivo")
    a.add_argument("--meta", type=float, default=90, help="%% de acerto sem ajuda combinado com o cliente")
    a.add_argument("--minimo", type=int, default=20, help="tentativas combinadas")
    a = s.add_parser("ruido", help="barulho do robô")
    a.add_argument("arquivo")
    a = s.add_parser("fatos", help="fatos com fonte")
    a.add_argument("--tema")
    o = p.parse_args(argv)
    try:
        return globals()["cmd_" + o.cmd](o)
    except Erro as e:
        print(f"ERRO: {e}", file=sys.stderr)
        return 2


def cmd_dia(o):
    r = dia(o.horas, o.uso, o.recarga, o.troca, o.carregadores, o.no_robo)
    print(f"Dia de {br(o.horas, 1)} h · {br(o.uso, 0)} min por carga · {br(o.recarga, 0)} min de recarga")
    if o.no_robo:
        print(f"O robô para {r['paradas']} vez(es) para carregar")
    else:
        c = "1 carregador" if o.carregadores == 1 else f"{o.carregadores} carregadores"
        print(f"Baterias: {r['baterias']} (com {c}) · trocas: {r['paradas']}")
    if not o.no_robo and r["paradas"]:
        lim = limite_recarga(o.horas, o.uso, o.recarga, o.troca, o.carregadores, r["baterias"])
        print(f"Vale com {br(o.uso, 0)} min de uso e recarga de até {lim} min. Cronometre os dois antes de contratar")
    print(f"Trabalhando: {hm(r['util'])} · parado: {hm(r['parado'])} · {br(100 * r['util'] / r['total'], 0)}% do dia")
    return 0


def cmd_conta(o):
    r = conta(o.diaria, o.compra, o.operador, o.reserva, o.dias)
    if r["empate"] is None:
        print("Comprar nunca empata: o seu operador custa o mesmo que a diária, ou mais")
    else:
        print(f"Comprar empata com alugar em {r['empate']} dias de uso no primeiro ano")
    if o.dias:
        print(f"Em {o.dias} dias: alugar {br(r['alugar'])} · comprar {br(r['comprar'])}")
        print("Sai mais barato: " + ("alugar" if r["alugar"] <= r["comprar"] else "comprar"))
    print("Fora da conta: imposto, seguro, transporte, treino do operador e revenda")
    return 0


def cmd_treino(o):
    r = treino(o.demos, o.minutos, o.perda, o.hora, o.robo_dia, o.computador, o.prova, o.horas_dia, o.ajuste, o.margem, o.rodadas)
    print(f"Gravar {r['gravar']} demonstrações para ficar com {o.demos} boas · {o.rodadas} rodada(s)")
    print(f"Tempo com o robô: {br(r['horas'], 1)} h, em {r['dias']} dia(s)")
    print(f"Pessoa {br(r['pessoa'])} + robô {br(r['robo'])} + computador {br(r['computador'])} = custo {br(r['custo'])}")
    print(f"Preço com {br(o.margem, 0)}% de margem: {br(r['preco'])} · sobra {br(r['preco'] - r['custo'])}")
    return 0


def cmd_aceite(o):
    r = aceite(ler(o.arquivo, ["tentativa", "acertou", "ajuda", "segundos"]), o.meta, o.minimo)
    print(f"Tentativas: {r['n']} · terminou certo: {r['certas']} · certo e sem ajuda: {r['sozinho']} ({br(r['taxa'], 0)}%)")
    print(f"Com essa amostra, espere pelo menos {br(r['piso'], 0)}% no uso real (95% de confiança, mesma cena)")
    print(f"Tempo do meio: {br(r['tempo'], 0)} s")
    if r["motivos"]:
        print("REPROVADO: " + "; ".join(r["motivos"]))
        return 1
    print("APROVADO no combinado")
    return 0


def cmd_ruido(o):
    fundo, itens = ruido(ler(o.arquivo, ["situacao", "db"]))
    print(f"Ambiente (robô desligado): {br(fundo, 1)} dB")
    for nome, n, m, dif, so in itens:
        fim = f"só o robô: {br(so, 1)} dB" if so is not None else "perto demais do ambiente para separar"
        print(f"{nome}: {br(m, 1)} dB em {n} medições · {br(dif, 1)} acima do ambiente · {fim}")
    print("Celular serve para comparar situações no mesmo lugar, não para laudo")
    return 0


def cmd_fatos(o):
    linhas = ler(AQUI / "dados" / "fatos.csv", ["id", "tema", "fato", "tipo", "quem_diz", "data_fonte", "url"])
    temas = sorted({l["tema"] for l in linhas})
    if o.tema and o.tema not in temas:
        raise Erro(f"tema desconhecido. Use: {', '.join(temas)}")
    for l in linhas:
        if not o.tema or l["tema"] == o.tema:
            print(f"- {l['fato']}\n  [{l['tipo']}] {l['quem_diz']}, {l['data_fonte']} · {l['url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
