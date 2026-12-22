# PLAYBOOK: Humanoide na Prática, da pasta vazia às contas com testes

Guia: https://inematds.github.io/humanoide-na-pratica/guia/ · Kit pronto: https://github.com/inematds/humanoide-na-pratica

## 1. O que você vai construir

```text
ficha da tarefa ─> dia (baterias) ─> conta (alugar ou comprar)
                                          │
gravar ─> treinar ─> provar 20 vezes ─> aceite ─> APROVADO (saída 0) / REPROVADO (saída 1)
                                          │
                         treino (custo e preço) ─> proposta
```

## 2. Antes de começar

Python 3.8 ou mais novo, sem dependências. Custo zero. Testado em Linux com Python 3.12 em 22/12/2026.

## 3. A árvore final

```text
humanoide-na-pratica/
├── humanoide.py            # as seis contas
├── dados/fatos.csv         # fatos com fonte
├── modelos/                # fichas para preencher
├── exemplos/               # dados inventados
└── testes/test_humanoide.py
```

## 4. Passo a passo

1. 🧠 Crie a pasta: `mkdir -p meu-humanoide/{dados,modelos,exemplos,testes} && cd meu-humanoide`.
2. 🧠 Copie deste repositório os arquivos da árvore acima, cada um para a mesma pasta. Para escrever as contas do zero com a sua IA, use os pedidos da seção 5.
3. ⚙️ Rode `python3 -m unittest discover -s testes`. Pronto quando sair `Ran 24 tests` e `OK`.
4. ⚙️ Rode `python3 humanoide.py dia`. Pronto quando sair `Baterias: 2 (com 1 carregador) · trocas: 3`.
5. ⚙️ Rode `python3 humanoide.py aceite exemplos/tentativas.csv; echo $?`. Pronto quando sair `REPROVADO` e o código `1`: o exemplo tem 17 acertos sem ajuda em 20.
6. 🧠 Troque os números pelos do seu orçamento e preencha a ficha.

## 5. Pedidos para a IA

**Bateria.** "Escreva em Python, só biblioteca padrão, uma função que receba horas de trabalho, minutos de uso por carga, minutos de recarga, minutos de troca e número de carregadores. Simule o rodízio e devolva o menor número de baterias em que o robô nunca espera carga. Recuse zero, negativo e NaN. Escreva os testes antes."

**Aceite.** "Leia um CSV com tentativa, acertou, ajuda e segundos. Conte como acerto só o que terminou certo e sem ajuda. Mostre a taxa, o limite inferior de Wilson unilateral a 95% e o tempo mediano. Saia com 1 se a taxa ficar abaixo da meta ou se houver menos tentativas que o combinado, e com 2 se o arquivo tiver erro."

**Ruído.** "Leia um CSV com situacao e db. Faça a média em energia, não a aritmética. Desconte o ambiente só quando a diferença for de 3 dB ou mais; abaixo disso, diga que não dá para separar."

## 6. Se algo der errado

| O que aparece | O que fazer |
|---|---|
| `falta a coluna …` | Compare a primeira linha do CSV com a do arquivo em `modelos/` |
| `escreva sim ou não` | A coluna aceita sim, não, 1 ou 0 |
| `falta a situação 'ambiente'` | Meça a sala com o robô desligado e use esse nome |
| `Comprar nunca empata` | O seu operador custa o mesmo que a diária, ou mais. Confira se a diária já inclui o operador |

## 7. Manter em dia

Preço e bateria mudam. A cada três meses, abra os links de `dados/fatos.csv`, atualize o fato e a coluna `conferido` e rode os testes. Não há agendamento: o kit não consulta a internet.
