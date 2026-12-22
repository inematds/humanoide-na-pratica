# PLAYBOOK: Humanoid in Practice, from an empty folder to tested calculations

Guide: https://inematds.github.io/humanoide-na-pratica/guia/en/ · Ready-to-use kit: https://github.com/inematds/humanoide-na-pratica

## 1. What you’ll build

```text
task sheet ─> dia (batteries) ─> conta (rent or buy)
                                          │
record ─> train ─> test 20 times ─> aceite ─> APROVADO (pass, exit 0) / REPROVADO (fail, exit 1)
                                          │
                         treino (cost and price) ─> proposal
```

## 2. Before you start

Python 3.8 or later, with no dependencies. Zero cost. Tested on Linux with Python 3.12 on 22/12/2026.

## 3. The final directory tree

```text
humanoide-na-pratica/
├── humanoide.py            # the six calculations
├── dados/fatos.csv         # facts with sources
├── modelos/                # forms to fill out (in Portuguese)
├── exemplos/               # made-up data
└── testes/test_humanoide.py
```

## 4. Step by step

1. 🧠 Create the folder with `mkdir -p meu-humanoide/{dados,modelos,exemplos,testes} && cd meu-humanoide`.
2. 🧠 Copy the files shown in the tree above from this repository, keeping each file in its corresponding folder. To write the calculations from scratch with your AI, use the prompts in section 5.
3. ⚙️ Run `python3 -m unittest discover -s testes`. You’re done when you see `Ran 24 tests` and `OK`.
4. ⚙️ Run `python3 humanoide.py dia`. You’re done when you see `Baterias: 2 (com 1 carregador) · trocas: 3` (the program outputs its results in Portuguese).
5. ⚙️ Run `python3 humanoide.py aceite exemplos/tentativas.csv; echo $?`. You’re done when you see `REPROVADO` and exit code `1`. The example has 17 unassisted successes out of 20 attempts.
6. 🧠 Replace the numbers with those from your budget and fill out the form.

## 5. AI prompts

**Batteries.** “Write a Python function using only the standard library. It should take the number of working hours, minutes of use per charge, minutes to recharge, minutes to swap a battery, and number of chargers. Simulate the battery rotation and return the minimum number of batteries needed so the robot never has to wait for a battery to charge. Reject zero, negative values, and NaN. Write the tests first.”

**Acceptance.** “Read a CSV with the columns `tentativa`, `acertou`, `ajuda`, and `segundos`. Count an attempt as a success only if it was completed correctly and without help. Show the success rate, the one-sided 95% Wilson lower confidence bound, and the median time. Exit with 1 if the rate falls below the target or there are fewer attempts than agreed, and with 2 if the file contains an error.”

**Noise.** “Read a CSV with the columns `situacao` and `db`. Average the readings on an energy basis. Subtract background noise only when the difference is 3 dB or more. If the difference is smaller, say that the two sources cannot be separated.”

## 6. If something goes wrong

| What you see | What to do |
|---|---|
| `falta a coluna …` | Compare the first line of the CSV with the first line of the file in `modelos/` |
| `escreva sim ou não` | The column accepts `sim`, `não`, 1, or 0 |
| `falta a situação 'ambiente'` | Measure the noise in the room with the robot turned off and use that label |
| `Comprar nunca empata` | Your operator costs as much as the daily rental rate or more. Check whether the daily rate already includes the operator |

## 7. Keeping it up to date

Prices and battery specifications change. Every three months, open the links in `dados/fatos.csv`, update the facts and the `conferido` column, and run the tests. Do this manually. The kit does not access the internet.