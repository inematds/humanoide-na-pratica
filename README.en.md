# Humanoid in Practice

[![Humanoid in Practice](guia/assets/banner-en.jpg)](https://inematds.github.io/humanoide-na-pratica/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A humanoid comes from the factory knowing how to walk, but it has yet to learn your job. This free kit shows you how to teach it a task, what services you can sell, and what it costs to keep the robot working, including batteries, noise, maintenance, and training. It’s for anyone considering renting or buying a robot or offering services with one. It includes calculators that run on your computer, templates you can fill in, and 33 facts with sources. You can use the calculators without owning a robot.

## 📖 User guide

- [Illustrated guide](https://inematds.github.io/humanoide-na-pratica/guia/en/)
- 🎬 Video: https://www.youtube.com/watch?v=x2M4PS5lG8Y (explainer, 2 min 55 s, in Portuguese)
- 🎬 Video: https://www.youtube.com/watch?v=oEaAQhRWu4Y (Short, 51 s, in Portuguese)
- [Playbook for building the kit from an empty folder](PLAYBOOK.en.md)
- Kit — this repository

Paste this into your AI assistant: “Read https://github.com/inematds/humanoide-na-pratica and explain in plain English what it calculates. Once I give you the go-ahead, run the battery and rent-or-buy calculations with my numbers.”

## How much it costs

The guide and the kit are free, and the calculations run on your computer with no usage fees. If you want help from an AI, it may require a paid subscription. The big expense is the robot: rentals in Brazil are advertised starting at R$8,999 per day, as seen on December 22, 2026.

- **🧠 AI:** Reads the kit, explains it in plain language, and runs the calculations with your permission. Uses your plan's limit. It's optional: you can follow the README without it.
- **⚙️ Software, no AI:** Calculations for batteries, renting or buying, training price, the task test, and noise. All in Python, without an internet connection and without using any AI.

## What’s in the kit

This kit helps you figure out, before you spend any money, what it costs to put a humanoid robot to work, how to teach it a task, and what price to quote your client. Here’s what you get:

**Calculations, facts, and templates**

- **[Workday battery calculator](humanoide.py)**: shows how many batteries you’ll need for the day, how many swaps or stops to expect, and how long the robot will be idle.
- **[Rent-or-buy calculator](humanoide.py)**: calculates how many days of use it takes for buying and renting to cost the same in the first year and shows which is cheaper based on how many days you plan to use the robot.
- **[Task training calculator](humanoide.py)**: adds up labor, robot, and computing costs and shows the hours of work, the total cost, and the price based on the margin you choose.
- **[Task test](humanoide.py)**: reads your trial records, counts only successes without help, and tells you whether the robot met the target you agreed on.
- **[Noise comparison](humanoide.py)**: reads the noise measurements you took with your phone and estimates the robot’s noise level when it’s far enough above the room’s background noise.
- **[33 facts with sources](dados/fatos.csv)**: covers pricing, batteries, services, and training, with a date, a link, and who said it for each entry.
- **[Task worksheet and recording plan](modelos)**: define what counts as success, when to stop attempting the task, and how to record demonstrations for the robot.
- **[Client proposal (in Portuguese)](modelos/proposta-de-treino.md)**: gives you a proposal you can adapt that covers what the client gets, how the task will be tested, what’s out of scope, the price, and the timeline.
- **[Robot maintenance routine and log (in Portuguese)](modelos/rotina-do-robo.md)**: lists what to check before, during, and after use and gives you a spreadsheet to log operating hours, falls, and costs.

**What else is included**

- **[Completed examples](exemplos)**: use made-up trial results and noise readings so you can see how the calculations work before entering your own data.
- **[Playbook](PLAYBOOK.en.md)**: shows you how to build the kit from an empty folder, with ready-to-use prompts for your AI assistant and fixes for common errors.
- **[24 automated tests](testes/test_humanoide.py)**: check that the calculations return the expected results, files with errors are rejected, and every fact has a source.

---

## Technical setup

Requires Python 3.8 or later and uses only the standard library. Verified on Linux with Python 3.12 on 22/12/2026. Runs without internet access, AI, or APIs.

```sh
git clone https://github.com/inematds/humanoide-na-pratica.git
cd humanoide-na-pratica
python3 -m unittest discover -s testes
```

The test output ends with `Ran 24 tests` and `OK` (the program itself displays its output in Portuguese).

| Command | What it does |
|---|---|
| `python3 humanoide.py dia` | Estimates how many batteries a workday requires and how long the robot sits idle |
| `python3 humanoide.py conta --diaria 8999 --compra 219000 --operador 600 --reserva 10 --dias 40` | Compares renting with buying and calculates how many days of use it takes for buying to break even in the first year |
| `python3 humanoide.py treino --hora 60 --robo-dia 1000 --computador 500 --rodadas 2 --margem 50` | Calculates the cost of teaching a task and the price to charge |
| `python3 humanoide.py aceite exemplos/tentativas.csv --meta 90` | Checks whether the task passed, counting only successes without assistance |
| `python3 humanoide.py ruido exemplos/ruido.csv` | Separates the robot’s noise from the room’s background noise |
| `python3 humanoide.py fatos --tema bateria` | Lists facts with their sources, dates, and links |

In the examples, R$8,999 and R$219,000 are prices advertised by a Brazilian rental company. The operator cost, reserve, hourly rate, daily robot cost, computer cost, and margin are sample values. Replace them with your own.

For a robot that recharges itself, run `python3 humanoide.py dia --uso 240 --recarga 24 --no-robo` (using figures from the 1X NEO spec sheet).

Exit codes are `0` for success, `1` for a failed acceptance test, and `2` for an input error.

### Files

- `humanoide.py` contains the calculators.
- `dados/fatos.csv` contains 33 facts, each with a category (manufacturer, SEC filing, press, rental company, our own calculation or measurement), date, and link.
- `modelos/` contains a task sheet, recording plan, proposal, robot operating routine, daily log, trial log, and noise log.
- `exemplos/` contains sample data for testing the calculations.
- `testes/` contains 24 tests covering the calculations, invalid files, and sources.

### How the calculations work

- **Workday** simulates battery rotation and returns the fewest batteries needed to keep the robot from ever waiting for a charge. The 108-minute recharge time is the theoretical minimum (9 Ah divided by 5 A). The program reports the longest recharge time for which the result still holds.
- **Training** treats margin as the share of the price you keep. At 50%, the price is twice the cost.
- **Acceptance** calculates the unassisted success rate and the 95% Wilson lower bound (a reasonable lower estimate given the number of trials).
- **Noise** averages sound levels on an energy basis, which is how sound adds up, and subtracts background noise when the difference is 3 dB or more.

## The process from start to finish

1. 🧠 Fill in `modelos/ficha-da-tarefa.md`. If any condition under “Pare aqui se” applies, choose another task.
2. ⚙️ Run `dia` and `conta` with your budget figures.
3. 🧠 Confirm with the seller that the version supports custom development.
4. 🧠 Record demonstrations following `modelos/plano-de-gravacao.md` with the manufacturer’s software ([xr_teleoperate](https://github.com/unitreerobotics/xr_teleoperate) for Unitree).
5. ⚙️ Train with [Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) or [unitree_lerobot](https://github.com/unitreerobotics/unitree_lerobot). This step is outside the kit and requires a graphics card.
6. 🧠 Copy the template (`cp modelos/tentativas.csv minha-prova.csv`), run the test, and record the results.
7. ⚙️ Run `python3 humanoide.py aceite minha-prova.csv`. If the test fails, record more demonstrations of the case that failed and return to step 4.
8. 🧠 To set your price, run `treino` and adapt `modelos/proposta-de-treino.md`.
9. 🧠 On each day of use, follow `modelos/rotina-do-robo.md` and fill in `modelos/diario.csv`.

## What we couldn’t verify

- The full G1 manual. Unitree’s support site and its mirrors blocked automated access on 22/12/2026. The operating routine draws on excerpts found in search results and on our own operations course.
- Noise levels for the G1, Digit, and Walker S2. We found no published measurements that described how they were taken.
- How UniStore splits the revenue. Sources disagree.
- The kit contains no measurements taken on a full-body robot.

## Keep learning

[The Humanoid Body](https://inematds.github.io/formacao-fth-anatomia-v72/) · [Teaching a Humanoid to Walk](https://inematds.github.io/formacao-fth-locomocao-v72/) · [From Simulation to the Real World](https://inematds.github.io/formacao-fth-sim2real-v72/) · [Whole-Body Control](https://inematds.github.io/formacao-fth-corpo-inteiro-v72/) · [Operating a Real Humanoid](https://inematds.github.io/formacao-fth-operar-v72/) · [Humanoid Yardstick](https://inematds.github.io/humanoide-em-casa/guia/)

## Self-learning

Add each new fact to `dados/fatos.csv` with its category, date, and link. Keep the manufacturer’s name next to any figure it provides.

## Lessons

- The charger specs can expose an unrealistic recharge claim. Divide the battery capacity (Ah) by the current (A) before accepting the advertised time.
- “Completed correctly” and “completed correctly without help” are different measures. Sell only what the robot can do without help.