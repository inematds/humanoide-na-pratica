# Humanoide en la práctica

[![Humanoide en la práctica](guia/assets/banner-es.jpg)](https://inematds.github.io/humanoide-na-pratica/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

El humanoide ya sale de fábrica sabiendo caminar, pero no sabe hacer tu trabajo. Este kit gratuito te muestra cómo enseñarle una tarea, qué puedes vender con lo que aprenda y cuánto cuesta mantener el robot trabajando, teniendo en cuenta la batería, el ruido, el mantenimiento y el entrenamiento. Está pensado para quienes consideran alquilar o comprar robots o prestar servicios con ellos. Incluye cálculos que puedes ejecutar en tu computadora, plantillas para rellenar y 32 datos con sus fuentes. Puedes usar los cálculos sin tener un robot.

## 📖 Guía de uso

- [Guía ilustrada](https://inematds.github.io/humanoide-na-pratica/guia/es/)
- [Playbook: de la carpeta vacía al kit](PLAYBOOK.es.md)
- Kit: este repositorio

Pega esto en tu IA: «Lee https://github.com/inematds/humanoide-na-pratica, explícame en lenguaje sencillo qué calcula y, cuando te dé el visto bueno, haz el cálculo de la batería y el de alquilar o comprar con mis cifras».

---

## Instalación técnica

Python 3.8 o posterior. Solo usa la biblioteca estándar. Verificado en Linux con Python 3.12 el 22/12/2026. Funciona sin internet, IA ni API.

```sh
git clone https://github.com/inematds/humanoide-na-pratica.git
cd humanoide-na-pratica
python3 -m unittest discover -s testes
```

La salida termina en `Ran 23 tests` y `OK` (el programa responde en portugués).

| Comando | Para qué sirve |
|---|---|
| `python3 humanoide.py dia` | Cuántas baterías requiere una jornada de trabajo y cuánto tiempo se queda parado el robot |
| `python3 humanoide.py conta --diaria 8999 --compra 219000 --operador 600 --reserva 10 --dias 40` | Si conviene alquilar o comprar y con cuántos días de uso se igualan los costes durante el primer año |
| `python3 humanoide.py treino --hora 60 --robo-dia 1000 --computador 500 --rodadas 2 --margem 50` | Coste y precio de enseñar una tarea |
| `python3 humanoide.py aceite exemplos/tentativas.csv --meta 90` | ¿Superó la tarea la prueba de aceptación? Solo cuentan los aciertos sin ayuda |
| `python3 humanoide.py ruido exemplos/ruido.csv` | Separa el ruido del robot del ruido de la sala |
| `python3 humanoide.py fatos --tema bateria` | Datos con su fuente, fecha y enlace |

En los ejemplos, R$ 8.999 y R$ 219.000 son precios anunciados por una empresa brasileña de alquiler. Sustituye los valores de ejemplo del operador, la reserva, la hora, el robot por día, la computadora y el margen por los tuyos.

Para un robot que se recarga solo, ejecuta `python3 humanoide.py dia --uso 240 --recarga 24 --no-robo` (cifras de la ficha del 1X NEO).

El código de salida `0` indica que todo salió bien, `1` indica que no se superó la prueba de aceptación y `2` indica un error en los datos de entrada.

### Archivos

- `humanoide.py` contiene los cálculos.
- `dados/fatos.csv` contiene 32 datos con su categoría (fabricante, documento presentado ante la SEC, prensa, empresa de alquiler, cálculo propio o medición propia), fecha y enlace.
- `modelos/` contiene la ficha de la tarea, el plan de grabación, la propuesta, la rutina del robot, el diario y los registros de intentos y ruido.
- `exemplos/` contiene datos ficticios para probar los cálculos.
- `testes/` contiene 23 pruebas de los cálculos, los archivos con errores y las fuentes.

### Cómo funcionan los cálculos

- **Día.** Simula la rotación y devuelve el número mínimo de baterías para que el robot nunca tenga que esperar a que se cargue una.
- **Aceptación.** Calcula la tasa de aciertos sin ayuda y el límite inferior de Wilson al 95% (el mínimo razonable que cabe esperar con esa cantidad de intentos).
- **Ruido.** Calcula el promedio en términos de energía, que es como se suma el sonido, y resta la contribución del ruido ambiente cuando la diferencia es de 3 dB o más.

## El proceso de principio a fin

1. 🧠 Rellena `modelos/ficha-da-tarefa.md`. Si se cumple alguna condición del apartado «Pare aqui se», elige otra tarea.
2. ⚙️ Ejecuta `dia` y `conta` con las cifras de tu presupuesto.
3. 🧠 Confirma con el vendedor si la versión admite desarrollos propios.
4. 🧠 Graba las demostraciones siguiendo `modelos/plano-de-gravacao.md` con el programa del fabricante ([xr_teleoperate](https://github.com/unitreerobotics/xr_teleoperate) en el caso de Unitree).
5. ⚙️ Entrena al robot con [Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) o [unitree_lerobot](https://github.com/unitreerobotics/unitree_lerobot). Este paso se realiza fuera del kit y requiere una tarjeta gráfica.
6. 🧠 Haz la prueba y registra los resultados en `modelos/tentativas.csv`.
7. ⚙️ Ejecuta `aceite`. Si el robot no supera la prueba, graba más demostraciones del caso que falló y vuelve al paso 4.
8. 🧠 Para fijar el precio, ejecuta `treino` y adapta `modelos/proposta-de-treino.md`.
9. 🧠 Cada día que uses el robot, sigue `modelos/rotina-do-robo.md` y rellena `modelos/diario.csv`.

## Lo que no pudimos verificar

- El manual completo del G1. El sitio de soporte de Unitree y sus espejos bloquearon la lectura automatizada el 22/12/2026. La rutina se basa en fragmentos citados en los resultados de búsqueda y en nuestro curso de operación.
- El ruido del G1, del Digit y del Walker S2. No encontramos mediciones publicadas que describieran el método utilizado.
- El reparto de los ingresos en UniStore. Las fuentes discrepan.
- El kit carece de mediciones realizadas en un robot de cuerpo completo.

## Sigue aprendiendo

[El cuerpo del humanoide](https://inematds.github.io/formacao-fth-anatomia-v72/) · [Enseñar a caminar](https://inematds.github.io/formacao-fth-locomocao-v72/) · [Del simulador al suelo](https://inematds.github.io/formacao-fth-sim2real-v72/) · [Cuerpo completo](https://inematds.github.io/formacao-fth-corpo-inteiro-v72/) · [Operar un humanoide real](https://inematds.github.io/formacao-fth-operar-v72/) · [Escala del humanoide](https://inematds.github.io/humanoide-em-casa/guia/)

## Autoaprendizaje

Cada dato nuevo se incorpora a `dados/fatos.csv` con su categoría, fecha y enlace. Las cifras del fabricante se registran junto con su nombre.

## Lecciones

- La ficha del cargador puede desmentir el tiempo de recarga prometido. Divide la capacidad de la batería (Ah) entre la corriente (A) antes de dar por bueno el tiempo anunciado.
- «Completó la tarea correctamente» y «completó la tarea correctamente sin ayuda» se contabilizan por separado. Vende solo el segundo resultado.