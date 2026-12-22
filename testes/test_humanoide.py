import contextlib
import csv
import io
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import humanoide as h  # noqa: E402


def roda(*args):
    o, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
        c = h.main(list(args))
    return c, o.getvalue(), e.getvalue()


class Dia(unittest.TestCase):
    def test_g1_8h_um_carregador(self):
        # 120 de uso + 5 de troca; recarga de 108 cabe nos 120 seguintes: 2 baterias bastam
        r = h.dia(8, 120, 108, 5, 1)
        self.assertEqual((r["baterias"], r["paradas"]), (2, 3))
        self.assertAlmostEqual(r["util"], 465)
        self.assertAlmostEqual(r["util"] + r["parado"], 480)

    def test_recarga_lenta_pede_mais_bateria(self):
        self.assertEqual(h.dia(8, 60, 150, 5, 3)["baterias"], 4)

    def test_um_carregador_lento_ainda_acha_saida(self):
        # com baterias cheias de sobra o dia fecha mesmo que o carregador não acompanhe
        r = h.dia(8, 60, 300, 5, 1)
        self.assertEqual(r["espera"], 0)
        self.assertGreaterEqual(r["baterias"], 5)

    def test_minimo_mesmo(self):
        r = h.dia(8, 60, 150, 5, 3)
        self.assertGreater(h._roda(480, 60, 150, 5, 3, r["baterias"] - 1)["espera"], 0)

    def test_limite_da_recarga(self):
        # a bateria que sai aos 120 min precisa voltar aos 245: cabe recarga de até 125 min
        self.assertEqual(h.limite_recarga(8, 120, 108, 5, 1, 2), 125)
        self.assertEqual(h.dia(8, 120, 125, 5, 1)["baterias"], 2)
        self.assertEqual(h.dia(8, 120, 126, 5, 1)["baterias"], 3)

    def test_no_robo(self):
        r = h.dia(8, 240, 24, no_robo=True)          # NEO: 4 h de uso, 6 min por hora
        self.assertEqual(r["paradas"], 1)
        self.assertAlmostEqual(r["parado"], 24)

    def test_dia_curto_nao_troca(self):
        r = h.dia(2, 120, 108)
        self.assertEqual((r["baterias"], r["paradas"], r["parado"]), (1, 0, 0))

    def test_entrada_ruim(self):
        for a in (["dia", "--horas", "0"], ["dia", "--uso", "nan"], ["dia", "--carregadores", "0"], ["dia", "--recarga", "-1"]):
            self.assertEqual(roda(*a)[0], 2, a)


class Conta(unittest.TestCase):
    def test_empate(self):
        r = h.conta(8999, 219000, 600, 10, 40)
        self.assertEqual(r["empate"], 29)            # 240900 / 8399 = 28,7
        self.assertAlmostEqual(r["alugar"], 359960)
        self.assertAlmostEqual(r["comprar"], 264900)

    def test_nunca(self):
        self.assertIsNone(h.conta(500, 1000, 500)["empate"])
        self.assertIn("nunca", roda("conta", "--diaria", "500", "--compra", "1000", "--operador", "500")[1])


class Treino(unittest.TestCase):
    def test_conta(self):
        r = h.treino(100, 3, 20, 50, 1000, 300, 20, 6, 0, 50)
        self.assertEqual((r["gravar"], r["dias"]), (125, 2))   # 145 x 3 min = 7,25 h
        self.assertAlmostEqual(r["custo"], 7.25 * 50 + 2000 + 300)
        self.assertAlmostEqual(r["preco"] - r["custo"], r["preco"] / 2)   # margem de 50% = metade do preço

    def test_rodadas(self):
        a, b = (h.treino(100, 3, 20, 50, 0, 300, rodadas=n) for n in (1, 2))
        self.assertAlmostEqual(b["custo"], 2 * a["custo"])

    def test_perda_total(self):
        self.assertEqual(roda("treino", "--hora", "50", "--perda", "100")[0], 2)
        self.assertEqual(roda("treino", "--hora", "50", "--margem", "100")[0], 2)


class Aceite(unittest.TestCase):
    def linhas(self, *t):
        return [dict(tentativa=i, acertou=a, ajuda=b, segundos="10") for i, (a, b) in enumerate(t)]

    def test_ajuda_nao_conta(self):
        r = h.aceite(self.linhas(*[("sim", "não")] * 18, ("sim", "sim"), ("não", "não")), 90)
        self.assertEqual((r["certas"], r["sozinho"]), (19, 18))
        self.assertEqual(r["motivos"], [])

    def test_wilson(self):
        self.assertAlmostEqual(h.piso(20, 20), 0.8809, places=3)
        self.assertEqual(h.piso(0, 0), 0)
        self.assertLess(h.piso(19, 20), 0.95)

    def test_poucas_tentativas(self):
        self.assertTrue(h.aceite(self.linhas(*[("sim", "não")] * 5), 90)["motivos"])

    def test_exemplo_reprova(self):
        c, o, _ = roda("aceite", str(RAIZ / "exemplos/tentativas.csv"))
        self.assertEqual(c, 1)
        self.assertIn("certo e sem ajuda: 17 (85%)", o)

    def test_arquivo_ruim(self):
        with tempfile.TemporaryDirectory() as d:
            for txt in ("", "a,b\n1,2\n", "tentativa,acertou,ajuda,segundos\n1,talvez,não,3\n",
                        "tentativa,acertou,ajuda,segundos\n1,sim,não,x\n", "tentativa,acertou,ajuda,segundos\n"):
                f = Path(d) / "x.csv"
                f.write_text(txt)
                self.assertEqual(roda("aceite", str(f))[0], 2, txt)
        self.assertEqual(roda("aceite", "nao-existe.csv")[0], 2)
        self.assertEqual(roda("aceite", str(RAIZ / "exemplos/tentativas.csv"), "--meta", "0")[0], 2)


class Ruido(unittest.TestCase):
    def test_media_de_energia(self):
        self.assertAlmostEqual(h.media_db([40, 60]), 57.03, places=2)
        self.assertAlmostEqual(h.media_db([50, 50]), 50)

    def test_separa(self):
        fundo, s = h.ruido([dict(situacao="ambiente", db="40"), dict(situacao="andando", db="50"), dict(situacao="parado", db="41")])
        d = {x[0]: x[4] for x in s}
        self.assertAlmostEqual(d["andando"], 49.54, places=2)
        self.assertIsNone(d["parado"])

    def test_sem_ambiente(self):
        with self.assertRaises(h.Erro):
            h.ruido([dict(situacao="andando", db="50")])

    def test_virgula_e_exemplo(self):
        self.assertEqual(h.numero("49,5", ""), 49.5)
        self.assertEqual(roda("ruido", str(RAIZ / "exemplos/ruido.csv"))[0], 0)


class Fatos(unittest.TestCase):
    def test_toda_linha_tem_fonte(self):
        with open(RAIZ / "dados/fatos.csv", encoding="utf-8") as f:
            r = list(csv.DictReader(f))
        self.assertGreaterEqual(len(r), 25)
        self.assertEqual(len({x["id"] for x in r}), len(r))
        for x in r:
            self.assertNotIn(None, x, x["id"])
            self.assertTrue(x["url"].startswith("https://"), x["id"])
            self.assertTrue(all((v or "").strip() for v in x.values()), x["id"])

    def test_tema(self):
        self.assertIn("22 dB", roda("fatos", "--tema", "ruído")[1])
        self.assertEqual(roda("fatos", "--tema", "xyz")[0], 2)


if __name__ == "__main__":
    unittest.main()
