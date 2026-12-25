# Humanoide en la Práctica

[![Humanoide en la Práctica](guia/assets/banner-es.jpg)](https://inematds.github.io/humanoide-na-pratica/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

El humanoide sale de fábrica sabiendo caminar, pero no sabe hacer tu trabajo. Este kit gratuito muestra cómo enseñarle una tarea, qué puedes vender con lo aprendido y cuánto cuesta mantener el robot en funcionamiento, incluidos la batería, el ruido, el mantenimiento y el entrenamiento. Está pensado para quienes quieren alquilar o comprar robots, o prestar servicios con ellos. Incluye cálculos que puedes ejecutar en tu computadora, plantillas para rellenar y 33 datos con sus fuentes. Puedes usar los cálculos aunque no tengas un robot.

## 📖 Guía de uso

- [Guía ilustrada](https://inematds.github.io/humanoide-na-pratica/guia/es/)
- 🎬 Video: https://www.youtube.com/watch?v=x2M4PS5lG8Y (explicativo, 2 min 55 s, en portugués)
- 🎬 Video: https://www.youtube.com/watch?v=oEaAQhRWu4Y (Short, 51 s, en portugués)
- [Playbook: de la carpeta vacía al kit](PLAYBOOK.es.md)
- Kit: este repositorio

Pega esto en tu IA: «Lee https://github.com/inematds/humanoide-na-pratica, explícame en lenguaje sencillo qué calcula y, cuando te dé el visto bueno, haz el cálculo de la batería y el de alquilar o comprar con mis cifras».

## Cuánto cuesta

La guía y el kit son gratuitos, y los cálculos se hacen en tu computadora sin cobro por uso. Si quieres la ayuda de una IA, puede requerir una suscripción de pago. El gasto grande es el robot: alquiler en Brasil anunciado desde R$ 8.999 por día, visto el 22/12/2026.

- **🧠 IA:** Lee el kit, lo explica en lenguaje sencillo y hace los cálculos con tu permiso. Gasta el límite de tu plan. Es opcional: puedes seguir el README sin ella.
- **⚙️ Programa, sin IA:** Cálculos de baterías, alquiler o compra, precio del entrenamiento, prueba de la tarea y ruido. Todo en Python, sin internet y sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a saber, antes de gastar, cuánto cuesta poner a trabajar a un humanoide, cómo enseñarle una tarea y qué precio proponerle al cliente. Para eso, recibes lo siguiente:

**Las cuentas, los datos y las plantillas**

- **[Cuenta del día de trabajo](humanoide.py)**: muestra cuántas baterías necesitas para el día, cuántos cambios de batería o paradas habrá y cuánto tiempo estará parado el robot.
- **[Cuenta de alquilar o comprar](humanoide.py)**: calcula con cuántos días de uso cuesta lo mismo comprar que alquilar durante el primer año y qué opción te sale más barata según los días que planeas usar el robot.
- **[Cuenta de enseñar una tarea](humanoide.py)**: suma los costos de la persona, el robot y la computadora, y muestra las horas de trabajo, el costo total y el precio con el margen que elijas.
- **[Prueba de la tarea](humanoide.py)**: lee los intentos que anotaste, cuenta solo los aciertos sin ayuda y te dice si el robot alcanzó la meta acordada.
- **[Comparación de ruido](humanoide.py)**: lee las mediciones que hiciste con el celular y separa el ruido del robot del ruido de la sala cuando la diferencia entre las mediciones lo permite.
- **[33 datos con su fuente](dados/fatos.csv)**: muestra datos sobre el precio, la batería, los servicios y el entrenamiento, con la fecha, quién los dio y un enlace a la fuente.
- **[Ficha de la tarea y plan de grabación](modelos)**: definen qué cuenta como acierto, cuándo dejar de intentar la tarea y cómo grabar las demostraciones para el robot.
- **[Propuesta para el cliente (en portugués)](modelos/proposta-de-treino.md)**: incluye un texto que puedes adaptar con lo que recibe el cliente, cómo se hace la prueba, qué queda fuera, el precio y el plazo.
- **[Rutina de cuidado y registro del robot (en portugués)](modelos/rotina-do-robo.md)**: indica qué revisar antes, durante y después del uso e incluye una hoja de cálculo para anotar horas de uso, caídas y costos.

**Qué más incluye**

- **[Ejemplos completos](exemplos)**: incluyen intentos y mediciones de ruido inventados para que veas cómo funcionan las cuentas antes de usar tus propios datos.
- **[Playbook](PLAYBOOK.es.md)**: te enseña a armar el kit desde una carpeta vacía, con instrucciones listas para darle a tu IA y soluciones a errores comunes.
- **[24 pruebas automáticas](testes/test_humanoide.py)**: comprueban que las cuentas den el resultado esperado, que se rechacen los archivos con errores y que cada dato tenga su fuente.

---

## Instalación técnica

Python 3.8 o superior, solo con la biblioteca estándar. Verificado en Linux con Python 3.12 el 22/12/2026. No usa internet, IA ni API.

```sh
git clone https://github.com/inematds/humanoide-na-pratica.git
cd humanoide-na-pratica
python3 -m unittest discover -s testes
```

La salida termina con `Ran 24 tests` y `OK` (el programa responde en portugués).

| Comando | Para qué sirve |
|---|---|
| `python3 humanoide.py dia` | Calcula cuántas baterías requiere una jornada de trabajo y cuánto tiempo queda parado el robot |
| `python3 humanoide.py conta --diaria 8999 --compra 219000 --operador 600 --reserva 10 --dias 40` | Compara el alquiler con la compra y calcula en cuántos días se igualan sus costos durante el primer año |
| `python3 humanoide.py treino --hora 60 --robo-dia 1000 --computador 500 --rodadas 2 --margem 50` | Calcula el costo y el precio de enseñar una tarea |
| `python3 humanoide.py aceite exemplos/tentativas.csv --meta 90` | Comprueba si la tarea supera la prueba contando solo los aciertos sin ayuda |
| `python3 humanoide.py ruido exemplos/ruido.csv` | Separa el sonido del robot del sonido de la sala |
| `python3 humanoide.py fatos --tema bateria` | Muestra los datos, quién los comunicó, la fecha y el enlace |

En los ejemplos, R$ 8.999 y R$ 219.000 son precios anunciados por una empresa brasileña de alquiler. El operador, la reserva, la tarifa por hora, el costo diario del robot, la computadora y el margen son valores de ejemplo. Sustitúyelos por los tuyos.

Si el robot se recarga solo, ejecuta `python3 humanoide.py dia --uso 240 --recarga 24 --no-robo` (cifras de la ficha del 1X NEO).

Códigos de salida: `0` ejecución correcta, `1` prueba de aceptación no superada, `2` error en los datos de entrada.

### Archivos

- `humanoide.py`: los cálculos.
- `dados/fatos.csv`: 33 datos, cada uno con su tipo (fabricante, documento presentado ante la SEC, prensa, empresa de alquiler, cálculo o medición propia), fecha y enlace.
- `modelos/`: ficha de la tarea, plan de grabación, propuesta, rutina del robot, diario, intentos y ruido.
- `exemplos/`: datos inventados para comprobar los cálculos.
- `testes/`: 24 pruebas de los cálculos, los archivos con errores y las fuentes.

### Cómo funcionan los cálculos

- **Día.** Simula la rotación y devuelve el número mínimo de baterías con el que el robot nunca tiene que esperar a que se cargue una. Los 108 minutos de recarga son el mínimo teórico (9 Ah divididos por 5 A). El programa indica hasta qué tiempo de recarga sigue siendo válido el resultado.
- **Entrenamiento.** El margen es la parte del precio que te quedas. Con un 50%, el precio es el doble del costo.
- **Aceptación.** Calcula la tasa de aciertos sin ayuda y el límite inferior de Wilson al 95% (el mínimo razonable que cabe esperar con esa cantidad de intentos).
- **Ruido.** Promedia los niveles en términos de energía, porque así se suma el sonido, y descuenta el ruido ambiente cuando la diferencia es de 3 dB o más.

## El proceso, de principio a fin

1. 🧠 Rellena `modelos/ficha-da-tarefa.md`. Si se cumple alguna condición de «Pare aqui se» (Detente aquí si), elige otra tarea.
2. ⚙️ Ejecuta `dia` y `conta` con las cifras de tu presupuesto.
3. 🧠 Confirma con el vendedor si la versión permite desarrollar software propio.
4. 🧠 Graba las demostraciones siguiendo `modelos/plano-de-gravacao.md`, con el programa del fabricante ([xr_teleoperate](https://github.com/unitreerobotics/xr_teleoperate) en el caso de Unitree).
5. ⚙️ Entrena con [Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) o [unitree_lerobot](https://github.com/unitreerobotics/unitree_lerobot). Este paso queda fuera del kit y requiere una tarjeta gráfica.
6. 🧠 Copia la plantilla (`cp modelos/tentativas.csv minha-prova.csv`), realiza la prueba y anota los resultados.
7. ⚙️ Ejecuta `python3 humanoide.py aceite minha-prova.csv`. Si el robot no supera la prueba, graba más demostraciones del caso en el que falló y vuelve al paso 4.
8. 🧠 Para fijar el precio, ejecuta `treino` y adapta `modelos/proposta-de-treino.md`.
9. 🧠 Cada día que uses el robot, sigue `modelos/rotina-do-robo.md` y rellena `modelos/diario.csv`.

## Qué no pudimos verificar

- El manual completo del G1. El sitio de soporte de Unitree y sus copias espejo bloquearon la lectura automatizada el 22/12/2026. La rutina se basa en fragmentos citados en los resultados de búsqueda y en nuestro curso de operación.
- El ruido del G1, del Digit y del Walker S2. No encontramos mediciones publicadas que describieran el método utilizado.
- El reparto del dinero en UniStore. Las fuentes discrepan.
- Ninguna medición del kit se realizó con un robot de cuerpo completo.

## Sigue aprendiendo

[El cuerpo del humanoide](https://inematds.github.io/formacao-fth-anatomia-v72/) · [Enseñar a caminar](https://inematds.github.io/formacao-fth-locomocao-v72/) · [Del simulador al suelo](https://inematds.github.io/formacao-fth-sim2real-v72/) · [Cuerpo completo](https://inematds.github.io/formacao-fth-corpo-inteiro-v72/) · [Manejar un humanoide real](https://inematds.github.io/formacao-fth-operar-v72/) · [Escala del Humanoide](https://inematds.github.io/humanoide-em-casa/guia/)

## Aprendizaje continuo

Cada dato nuevo se añade a `dados/fatos.csv` con su tipo, fecha y enlace. Las cifras de los fabricantes se mantienen junto al nombre del fabricante correspondiente.

## Lecciones

- La ficha del cargador puede desmentir el tiempo de recarga prometido. Divide la capacidad de la batería (Ah) entre la corriente (A) antes de dar por bueno el tiempo anunciado.
- «Completó bien la tarea» y «completó bien la tarea sin ayuda» se contabilizan por separado. Vende solo la segunda.