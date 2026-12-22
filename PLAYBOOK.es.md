# PLAYBOOK: Humanoide en la Práctica, de la carpeta vacía a los cálculos con pruebas

Guía: https://inematds.github.io/humanoide-na-pratica/guia/es/ · Kit listo: https://github.com/inematds/humanoide-na-pratica

## 1. Qué vas a construir

```text
ficha de la tarea ─> dia (baterías) ─> conta (alquilar o comprar)
                                          │
grabar ─> entrenar ─> probar 20 veces ─> aceite ─> APROVADO (aprobado, salida 0) / REPROVADO (reprobado, salida 1)
                                          │
                         treino (costo y precio) ─> propuesta
```

## 2. Antes de empezar

Python 3.8 o posterior, sin dependencias. Costo cero. Probado en Linux con Python 3.12 el 22/12/2026.

## 3. El árbol final

```text
humanoide-na-pratica/
├── humanoide.py            # las seis cuentas
├── dados/fatos.csv         # datos con fuente
├── modelos/                # fichas para rellenar (en portugués)
├── exemplos/               # datos inventados
└── testes/test_humanoide.py
```

## 4. Paso a paso

1. 🧠 Crea la carpeta con `mkdir -p meu-humanoide/{dados,modelos,exemplos,testes} && cd meu-humanoide`.
2. 🧠 Copia de este repositorio los archivos del árbol anterior y coloca cada uno en la carpeta correspondiente. Para escribir los cálculos desde cero con tu IA, usa las instrucciones de la sección 5.
3. ⚙️ Ejecuta `python3 -m unittest discover -s testes`. Las pruebas habrán pasado cuando aparezcan `Ran 24 tests` y `OK` (el programa `humanoide.py` muestra sus mensajes en portugués).
4. ⚙️ Ejecuta `python3 humanoide.py dia`. Comprueba que aparezca `Baterias: 2 (com 1 carregador) · trocas: 3`.
5. ⚙️ Ejecuta `python3 humanoide.py aceite exemplos/tentativas.csv; echo $?`. Comprueba que aparezcan `REPROVADO` y el código `1`, ya que el ejemplo tiene 17 aciertos sin ayuda en 20 intentos.
6. 🧠 Sustituye los números por los de tu presupuesto y completa la ficha.

## 5. Instrucciones para la IA

**Batería.** «Escribe en Python, usando solo la biblioteca estándar, una función que reciba las horas de trabajo, los minutos de uso por carga, los minutos de recarga, los minutos de cambio y el número de cargadores. Simula la rotación y devuelve el menor número de baterías con el que el robot nunca tiene que esperar a que se cargue una. Rechaza el cero, los valores negativos y NaN. Escribe primero las pruebas».

**Aceptación.** «Lee un CSV con las columnas `tentativa`, `acertou`, `ajuda` y `segundos`. Cuenta como acierto solo los intentos que terminaron correctamente y sin ayuda. Muestra la tasa de aciertos, el límite inferior unilateral de Wilson al 95% y el tiempo mediano. Devuelve el código 1 si la tasa queda por debajo del objetivo o si hay menos intentos de los acordados, y el código 2 si hay un error en el archivo».

**Ruido.** «Lee un CSV con las columnas `situacao` y `db`. Calcula la media de los niveles en términos de energía. Descuenta el ruido ambiental solo cuando la diferencia sea de 3 dB o más. Por debajo de ese umbral, indica que no se pueden separar».

## 6. Si algo sale mal

| Qué aparece | Qué hacer |
|---|---|
| `falta a coluna …` | Compara la primera línea del CSV con la del archivo en `modelos/` |
| `escreva sim ou não` | La columna admite `sim`, `não`, 1 o 0 |
| `falta a situação 'ambiente'` | Mide el ruido de la sala con el robot apagado y usa ese nombre |
| `Comprar nunca empata` | Tu operador cuesta tanto como la tarifa diaria o más. Comprueba si la tarifa diaria ya incluye al operador |

## 7. Mantenerlo al día

Los precios y las baterías cambian. Cada tres meses, abre los enlaces de `dados/fatos.csv`, actualiza el dato y la columna `conferido` y ejecuta las pruebas. La revisión es manual, ya que el kit funciona sin consultar internet.