# PLAYBOOK: Humanoid in Practice, from an empty folder to tested calculations

[Guide](https://inematds.github.io/humanoide-na-pratica/guia/en/) · [Ready-to-use kit](https://github.com/inematds/humanoide-na-pratica)

## 1. What you’ll build

```text
ficha da tarefa ─> dia (baterias) ─> conta (alugar ou comprar)
                                          │
gravar ─> treinar ─> provar 20 vezes ─> aceite ─> APROVADO (saída 0) / REPROVADO (saída 1)
                                          │
                         treino (custo e preço) ─> proposta
```

## 2. Before you start

Python 3.8 or later, with no dependencies. Zero cost. Tested on Linux with Python 3.12 on 22/12/2026.

## 3. The final directory tree

```text
humanoide-na-pratica/
├── humanoide.py            # as seis contas
├── dados/fatos.csv         # fatos com fonte
├── modelos/                # fichas para preencher
├── exemplos/               # dados inventados
└── testes/test_humanoide.py
```

## 4. Step by step

1. 🧠 Create the folder with `mkdir -p meu-humanoide/{dados,modelos,exemplos,testes} && cd meu-humanoide`.
2. 🧠 Copy the files from this repository into the matching folders in the tree above. To write the calculations from scratch with your AI, use the prompts in section 5.
3. ⚙️ Run `python3 -m unittest discover -s testes`. Look for `Ran 23 tests` and `OK` (the `humanoide.py` program itself responds in Portuguese).
4. ⚙️ Run `python3 humanoide.py dia`. Look for `Baterias: 2 (com 1 carregador) · trocas: 3`.
5. ⚙️ Run `python3 humanoide.py aceite exemplos/tentativas.csv; echo $?`. Expect `REPROVADO` and exit code `1` because the example has 17 unassisted successes in 20 attempts.
6. 🧠 Replace the numbers with your budget figures and fill out the worksheet.

## 5. AI prompts

**Battery.** “Using only the Python standard library, write a function that takes working hours, minutes of use per charge, minutes to recharge, minutes to swap a battery, and the number of chargers. Simulate battery rotation and return the fewest batteries needed so the robot never has to wait for a battery to charge. Reject zero, negative values, and NaN. Write the tests first.”

**Acceptance.** “Read a CSV with the columns `tentativa`, `acertou`, `ajuda`, and `segundos`. Count only attempts that finished successfully without assistance. Show the success rate, the one-sided 95% Wilson lower bound, and the median time. Exit with 1 if the rate falls below the target or there are fewer attempts than agreed. Exit with 2 if the file contains an error.”

**Noise.** “Read a CSV with the columns `situacao` and `db`. Calculate the average in the energy domain. Subtract the background noise only when the difference is 3 dB or more. Below that threshold, report that the two sources can’t be separated.”

## 6. If something goes wrong

| What you see | What to do |
|---|---|
| `falta a coluna …` | Compare the first line of the CSV with the first line of the file in `modelos/` |
| `escreva sim ou não` | The column accepts `sim`, `não`, `1`, or `0` |
| `falta a situação 'ambiente'` | Measure the room with the robot turned off and use `ambiente` as the label |
| `Comprar nunca empata` | Your operator costs at least as much as the daily rental rate. Check whether the rate already includes the operator |

## 7. Keeping it up to date

Prices and battery specifications change. Every three months, open the links in `dados/fatos.csv`, update the recorded facts and the `conferido` column, and run the tests. The kit runs offline, so schedule this check yourself.