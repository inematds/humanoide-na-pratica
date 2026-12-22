# Humanoid in Practice

[![Humanoid in Practice](guia/assets/banner-en.jpg)](https://inematds.github.io/humanoide-na-pratica/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A humanoid robot leaves the factory knowing how to walk, but it doesn’t know how to do your job. This free kit shows you how to teach it a task, what you can sell as a service, and what it costs to keep the robot working, including batteries, noise, maintenance, and training. It’s for anyone considering renting, buying, or offering services with robots. It includes calculators that run on your computer, templates to fill out, and 32 facts with sources. You can use the calculators without owning a robot.

## 📖 User guide

- [Illustrated guide](https://inematds.github.io/humanoide-na-pratica/guia/en/)
- [Playbook for building the kit from an empty folder](PLAYBOOK.en.md)
- **Kit** — this repository

Paste this into your AI assistant. “Read https://github.com/inematds/humanoide-na-pratica, explain in plain language what it calculates, and, once I say yes, run the battery and rent-or-buy calculations with my numbers.”

---

## Technical setup

Requires Python 3.8 or newer and uses only the standard library. Verified on Linux with Python 3.12 on 22/12/2026. It runs without internet access, AI, or APIs.

```sh
git clone https://github.com/inematds/humanoide-na-pratica.git
cd humanoide-na-pratica
python3 -m unittest discover -s testes
```

The test output ends with `Ran 23 tests` and `OK` (the program itself reports results in Portuguese).

| Command | What it does |
|---|---|
| `python3 humanoide.py dia` | Calculates how many batteries a workday requires and how long the robot sits idle |
| `python3 humanoide.py conta --diaria 8999 --compra 219000 --operador 600 --reserva 10 --dias 40` | Compares renting with buying and shows how many days of use it takes to break even on a purchase in the first year |
| `python3 humanoide.py treino --hora 60 --robo-dia 1000 --computador 500 --rodadas 2 --margem 50` | Calculates the cost and price of teaching a task |
| `python3 humanoide.py aceite exemplos/tentativas.csv --meta 90` | Checks whether the task passed, counting only unassisted successes |
| `python3 humanoide.py ruido exemplos/ruido.csv` | Separates the robot’s noise from the room’s background noise |
| `python3 humanoide.py fatos --tema bateria` | Lists facts with who reported them, the date, and a link |

In the examples, R$ 8.999 and R$ 219.000 are prices advertised by a Brazilian rental company. The operator cost, reserve, hourly rate, daily robot rate, computer cost, and margin are sample values you can replace with your own.

For a robot that charges itself, run `python3 humanoide.py dia --uso 240 --recarga 24 --no-robo` (using figures from the 1X NEO spec sheet).

Exit codes are `0` for success, `1` for a failed acceptance test, and `2` for an input error.

### Files

- `humanoide.py` contains the calculators.
- `dados/fatos.csv` contains 32 facts, each with a type (manufacturer, SEC filing, press, rental company, our own calculation, or our own measurement), date, and link.
- `modelos/` contains templates for the task sheet, recording plan, proposal, robot routine, daily log, trials, and noise measurements.
- `exemplos/` contains synthetic data for testing the calculations.
- `testes/` contains 23 tests covering the calculations, malformed files, and sources.

### How the calculations work

- **Workday** — Simulates battery rotation and returns the smallest number of batteries that lets the robot work without waiting for one to charge.
- **Acceptance test** — Calculates the unassisted success rate and the 95% Wilson lower bound, a reasonable lower estimate given the number of trials.
- **Noise** — Averages sound levels by energy, since sound energy is additive, and subtracts background noise when the difference is 3 dB or more.

## The process from start to finish

1. 🧠 Fill out `modelos/ficha-da-tarefa.md`. If any of the conditions under “Stop here if” apply, choose a different task.
2. ⚙️ Run `dia` and `conta` with the figures from your budget.
3. 🧠 Confirm with the seller that the version supports custom development.
4. 🧠 Record demonstrations by following `modelos/plano-de-gravacao.md` and using the manufacturer’s software. For Unitree, use [xr_teleoperate](https://github.com/unitreerobotics/xr_teleoperate).
5. ⚙️ Train with [Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) or [unitree_lerobot](https://github.com/unitreerobotics/unitree_lerobot). This step is outside the kit and requires a graphics card.
6. 🧠 Run the acceptance trials and log the results in `modelos/tentativas.csv`.
7. ⚙️ Run `aceite`. If the task fails, record more demonstrations of the case that failed and return to step 4.
8. 🧠 To price the service, run `treino` and adapt `modelos/proposta-de-treino.md`.
9. 🧠 Each day you use the robot, follow `modelos/rotina-do-robo.md` and fill out `modelos/diario.csv`.

## What we couldn’t verify

- **The full G1 manual.** Unitree’s support site and the mirrors blocked automated access on 22/12/2026. The routine draws on excerpts quoted in search results and on our robot operation course.
- **Noise levels for the G1, Digit, and Walker S2.** We found no published measurements that described the method.
- **How UniStore splits revenue.** The sources disagree.
- The kit contains no measurements taken on a full-body robot.

## Keep learning

[Humanoid anatomy](https://inematds.github.io/formacao-fth-anatomia-v72/) · [Teaching a robot to walk](https://inematds.github.io/formacao-fth-locomocao-v72/) · [From simulation to the real world](https://inematds.github.io/formacao-fth-sim2real-v72/) · [Whole-body control](https://inematds.github.io/formacao-fth-corpo-inteiro-v72/) · [Operating a real humanoid](https://inematds.github.io/formacao-fth-operar-v72/) · [Humanoid evaluation guide](https://inematds.github.io/humanoide-em-casa/guia/)

## Self-learning

Add each new fact to `dados/fatos.csv` with its type, date, and link. Keep the manufacturer’s name next to any figure it reports.

## Lessons

- Check charging claims against the charger’s spec sheet. Divide the battery capacity (Ah) by the charging current (A) before accepting the advertised charging time.
- “Completed correctly” and “completed correctly without help” are different metrics. Sell only the performance the robot can deliver without help.