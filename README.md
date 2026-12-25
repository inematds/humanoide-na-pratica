# Humanoide na Prática

[![Humanoide na Prática](guia/assets/banner.jpg)](https://inematds.github.io/humanoide-na-pratica/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O humanoide já sai da fábrica sabendo andar, mas não sabe fazer o seu trabalho. Este kit gratuito mostra como ensinar uma tarefa a ele, o que dá para vender com isso e quanto custa manter o robô trabalhando: bateria, barulho, manutenção e treino. Serve para quem pensa em alugar, comprar ou prestar serviço com robôs. Traz contas que rodam no seu computador, modelos para preencher e 33 fatos com fonte. Você não precisa ter um robô para usar as contas.

## 📖 Guia de uso

- [Guia ilustrado](https://inematds.github.io/humanoide-na-pratica/guia/)
- 🎬 Vídeo: https://www.youtube.com/watch?v=x2M4PS5lG8Y (explicativo, 2 min 55 s)
- 🎬 Vídeo: https://www.youtube.com/watch?v=oEaAQhRWu4Y (Short, 51 s)
- [Playbook: da pasta vazia ao kit](PLAYBOOK.md)
- Kit: este repositório

Cole na sua IA: "Leia https://github.com/inematds/humanoide-na-pratica, me explique em linguagem simples o que ele calcula e, com o meu sim, rode a conta da bateria e a de alugar ou comprar com os meus números."

## Quanto custa

O guia e o kit são gratuitos, e as contas rodam no seu computador sem cobrança por uso. Se quiser a ajuda de uma IA, ela pode exigir assinatura paga. O gasto grande é o robô: aluguel no Brasil anunciado a partir de R$ 8.999 por dia, visto em 22/12/2026.

- **🧠 IA:** Lê o kit, explica em linguagem simples e roda as contas com o seu sim. Gasta o limite do seu plano. É opcional: dá para seguir o README sem ela.
- **⚙️ Programa, sem IA:** Contas de bateria, aluguel ou compra, preço do treino, prova da tarefa e barulho. Tudo em Python, sem internet e sem gastar IA.

## O que vem no kit

Este kit serve para você saber, antes de gastar, quanto custa pôr um humanoide para trabalhar, como ensinar uma tarefa a ele e que preço propor ao cliente. Para isso, você recebe:

**As contas, os fatos e os modelos**

- **[Conta do dia de trabalho](humanoide.py)**: mostra quantas baterias o dia pede, quantas trocas ou paradas haverá e quanto tempo o robô fica parado.
- **[Conta de alugar ou comprar](humanoide.py)**: calcula em quantos dias de uso a compra empata com o aluguel no primeiro ano e, com os seus dias, o que sai mais barato.
- **[Conta de ensinar uma tarefa](humanoide.py)**: soma pessoa, robô e computador e mostra as horas de trabalho, o custo e o preço com a margem que você escolher.
- **[Prova da tarefa](humanoide.py)**: lê as tentativas anotadas, conta só os acertos sem ajuda e diz se o robô passou na meta combinada.
- **[Comparação de barulho](humanoide.py)**: lê as medições que você fez com o celular e separa o som do robô do som da sala, quando a diferença permite.
- **[33 fatos com fonte](dados/fatos.csv)**: mostra informações sobre preço, bateria, serviços e treino, com quem disse, data e link.
- **[Ficha da tarefa e plano de gravação](modelos)**: definem o que conta como certo, quando desistir da tarefa e como gravar as demonstrações para o robô.
- **[Proposta para o cliente](modelos/proposta-de-treino.md)**: traz um texto para adaptar, com o que o cliente recebe, como é a prova, o que fica de fora, preço e prazo.
- **[Rotina e diário do robô](modelos/rotina-do-robo.md)**: lista o que olhar antes, durante e depois do uso e dá uma planilha para anotar horas, quedas e custos.

**O que vem junto**

- **[Exemplos preenchidos](exemplos)**: trazem tentativas e medições de barulho inventadas, para você ver as contas funcionando antes de usar as suas.
- **[Playbook](PLAYBOOK.md)**: ensina a montar o kit da pasta vazia, com pedidos prontos para a sua IA e soluções para erros comuns.
- **[24 testes automáticos](testes/test_humanoide.py)**: conferem se as contas dão o resultado esperado, se arquivos com erro são recusados e se cada fato tem fonte.

---

## Instalação técnica

Python 3.8 ou mais novo, só biblioteca padrão. Conferido em Linux com Python 3.12 em 22/12/2026. Não usa internet, IA nem API.

```sh
git clone https://github.com/inematds/humanoide-na-pratica.git
cd humanoide-na-pratica
python3 -m unittest discover -s testes
```

A saída termina em `Ran 24 tests` e `OK`.

| Comando | Para que serve |
|---|---|
| `python3 humanoide.py dia` | Quantas baterias um dia de trabalho pede, e quanto o robô fica parado |
| `python3 humanoide.py conta --diaria 8999 --compra 219000 --operador 600 --reserva 10 --dias 40` | Alugar ou comprar, e em quantos dias a compra empata no primeiro ano |
| `python3 humanoide.py treino --hora 60 --robo-dia 1000 --computador 500 --rodadas 2 --margem 50` | Custo e preço de ensinar uma tarefa |
| `python3 humanoide.py aceite exemplos/tentativas.csv --meta 90` | A tarefa passou? Só conta o acerto sem ajuda |
| `python3 humanoide.py ruido exemplos/ruido.csv` | Separa o som do robô do som da sala |
| `python3 humanoide.py fatos --tema bateria` | Fatos com quem disse, data e link |

Nos exemplos, R$ 8.999 e R$ 219.000 são preços anunciados por uma locadora brasileira. Operador, reserva, hora, robô por dia, computador e margem são valores de exemplo: troque pelos seus.

Robô que carrega sozinho: `python3 humanoide.py dia --uso 240 --recarga 24 --no-robo` (números da ficha do 1X NEO).

Saídas: `0` certo, `1` reprovado no aceite, `2` erro de entrada.

### Arquivos

- `humanoide.py`: as contas.
- `dados/fatos.csv`: 33 fatos, cada um com tipo (fabricante, documento na SEC, imprensa, locadora, conta ou medição nossa), data e link.
- `modelos/`: ficha da tarefa, plano de gravação, proposta, rotina do robô, diário, tentativas e ruído.
- `exemplos/`: dados inventados para testar as contas.
- `testes/`: 24 testes das contas, dos arquivos com erro e das fontes.

### Como as contas funcionam

- **Dia:** simula o rodízio e devolve o menor número de baterias em que o robô nunca espera a carga. Os 108 minutos de recarga são o mínimo teórico (9 Ah divididos por 5 A); o programa diz até que recarga o resultado vale.
- **Treino:** margem é a parte do preço que fica com você. Com 50%, o preço é o dobro do custo.
- **Aceite:** calcula a taxa de acerto sem ajuda e o piso de Wilson a 95% (o mínimo razoável a esperar com aquela quantidade de tentativas).
- **Ruído:** faz a média em energia, que é como o som se soma, e desconta o ambiente quando a diferença é de 3 dB ou mais.

## O processo, do início ao fim

1. 🧠 Preencha `modelos/ficha-da-tarefa.md`. Se cair em "Pare aqui se", escolha outra tarefa.
2. ⚙️ Rode `dia` e `conta` com os números do seu orçamento.
3. 🧠 Confirme com o vendedor se a versão aceita desenvolvimento próprio.
4. 🧠 Grave as demonstrações seguindo `modelos/plano-de-gravacao.md`, com o programa do fabricante ([xr_teleoperate](https://github.com/unitreerobotics/xr_teleoperate), no caso da Unitree).
5. ⚙️ Treine com o [Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) ou o [unitree_lerobot](https://github.com/unitreerobotics/unitree_lerobot). Este passo não faz parte do kit e pede placa de vídeo.
6. 🧠 Copie o modelo (`cp modelos/tentativas.csv minha-prova.csv`), faça a prova e anote.
7. ⚙️ Rode `python3 humanoide.py aceite minha-prova.csv`. Reprovou: grave mais do caso que falhou e volte ao passo 4.
8. 🧠 Para cobrar, rode `treino` e adapte `modelos/proposta-de-treino.md`.
9. 🧠 Em cada dia de uso, siga `modelos/rotina-do-robo.md` e preencha `modelos/diario.csv`.

## O que não conseguimos conferir

- O manual completo do G1: o site de suporte da Unitree e os espelhos bloquearam a leitura automática em 22/12/2026. A rotina usa trechos citados em buscas e o nosso curso de operação.
- O ruído do G1, do Digit e do Walker S2: não achamos medição publicada com método.
- A divisão do dinheiro na UniStore: as fontes discordam.
- Nenhuma medição do kit foi feita em robô de corpo inteiro.

## Continue aprendendo

[O corpo do humanoide](https://inematds.github.io/formacao-fth-anatomia-v72/) · [Ensinar a andar](https://inematds.github.io/formacao-fth-locomocao-v72/) · [Do simulador ao chão](https://inematds.github.io/formacao-fth-sim2real-v72/) · [Corpo inteiro](https://inematds.github.io/formacao-fth-corpo-inteiro-v72/) · [Operar um humanoide real](https://inematds.github.io/formacao-fth-operar-v72/) · [Régua do Humanoide](https://inematds.github.io/humanoide-em-casa/guia/)

## Self-learning

Cada fato novo entra em `dados/fatos.csv` com tipo, data e link. Número de fabricante continua com o nome do fabricante ao lado.

## Lessons

- A ficha do carregador desmente promessa de recarga: divida a carga da bateria (Ah) pela corrente (A) antes de aceitar o tempo anunciado.
- "Terminou certo" e "terminou certo sem ajuda" são contas diferentes. Venda só a segunda.
