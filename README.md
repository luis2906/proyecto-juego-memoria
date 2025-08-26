# Juego de Memoria Visual en Python (Tkinter)

## Descripción
Este proyecto es un **juego de memoria visual** desarrollado en Python usando la biblioteca Tkinter para la interfaz gráfica. El objetivo es encontrar todos los pares de cartas en el menor número de intentos posible. El juego permite seleccionar el tamaño del tablero y cuenta con una interfaz moderna y amigable con colores pasteles.

## Evolución del Proyecto
- **Prompt inicial:**
  > Quiero crear un juego de memoria visual con Python tkinter, que tenga una cuadrícula de cartas volteadas que se descubren al hacer clic y si coincide quedan reveladas. Si no, se vuelven a ocultar. Muestra un contador de intentos y una interfaz profesional y amigable.

- **Mejoras progresivas:**
  - Se agregaron opciones para elegir el tamaño del tablero.
  - Se mejoró la interfaz con colores pasteles y diseño moderno.
  - Se corrigieron bugs de interacción rápida y se mejoró la experiencia de usuario.
  - Se agregó la opción de reiniciar el juego y volver a seleccionar el tamaño.

- **Refactorización final:**
  - El código fue reorganizado para cumplir con los **principios SOLID** y el **patrón Strategy**, separando la lógica, la interfaz y las estrategias de emparejamiento en diferentes archivos y clases.

## Principios SOLID aplicados
- **S (Single Responsibility):** Cada clase tiene una única responsabilidad (lógica, interfaz, carta, estrategia).
- **O (Open/Closed):** El sistema permite agregar nuevas estrategias de emparejamiento sin modificar la lógica principal.
- **L (Liskov Substitution):** Las estrategias pueden ser intercambiadas sin afectar el funcionamiento del juego.
- **I (Interface Segregation):** La interfaz de estrategia es simple y específica.
- **D (Dependency Inversion):** La lógica del juego depende de una abstracción (estrategia), no de una implementación concreta.

## Patrón Strategy
La lógica de emparejamiento de cartas se implementa mediante el patrón Strategy. Esto permite cambiar fácilmente la forma en que se determina si dos cartas forman un par, simplemente creando una nueva clase de estrategia que implemente la interfaz `MatchStrategy`.

## Estructura del Proyecto
```
card.py        # Clase Card (representa una carta)
strategy.py    # Interfaz MatchStrategy y SimpleMatchStrategy
logic.py       # Lógica del juego (MemoryGameLogic)
gui.py         # Interfaz gráfica (MemoryGameGUI)
selector.py    # Selector de tamaño y arranque del juego
README.md      # Este archivo
```

## ¿Cómo ejecutar el juego?
1. Asegúrate de tener Python 3 instalado.
2. Instala Tkinter si no lo tienes (en la mayoría de instalaciones de Python ya viene incluido).
3. Ejecuta el archivo `selector.py`:

```bash
python3 selector.py
```

## ¿Cómo extender el juego?
- **Nuevas estrategias:**
  - Crea una nueva clase en `strategy.py` que herede de `MatchStrategy` y define tu lógica de emparejamiento.
  - Inyéctala en `MemoryGameLogic` al crear la instancia.
- **Cambiar la interfaz:**
  - Modifica `gui.py` para personalizar la experiencia visual.
- **Agregar tests:**
  - Puedes crear archivos de test para cada módulo siguiendo la misma separación de responsabilidades.

## ¿Cómo generar un ejecutable?

Puedes crear un ejecutable de este juego usando [PyInstaller](https://pyinstaller.org/):

1. Instala PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Ubícate en la carpeta del proyecto:
   ```bash
   cd /ruta/a/tu/proyecto
   ```
3. Genera el ejecutable (el punto de entrada es `selector.py`):
   ```bash
   pyinstaller --onefile --windowed selector.py
   ```
   - `--onefile`: genera un solo archivo ejecutable.
   - `--windowed`: evita que se abra una consola negra junto a la ventana (opcional, pero recomendable para apps gráficas).

4. El ejecutable estará en la carpeta `dist/`.

**Notas:**
- Si usas imágenes, fuentes u otros recursos externos, deberás incluirlos y ajustar el path en tu código.
- Para un ícono personalizado, agrega `--icon=icono.ico` al comando.
- El ejecutable generado es para el sistema operativo donde corres PyInstaller.

## Créditos
Desarrollado con ayuda de IA y siguiendo buenas prácticas de arquitectura de software.
Curso de udemy tomado por el instructor [Federico Garay](https://sourcemeridian.udemy.com/user/fedegaray/)

## Referencia: Código original

El archivo `memoria_tkinter.py` (si está presente en el proyecto) es una referencia del estado original del juego antes de la refactorización. En ese archivo, toda la lógica y la interfaz estaban mezcladas en una sola clase, sin separación de responsabilidades ni uso de patrones de diseño. Puedes consultarlo para comparar cómo evolucionó el proyecto hacia una arquitectura profesional basada en SOLID y Strategy.

## Instalación de dependencias

Antes de ejecutar o empaquetar el juego, instala las dependencias con:

```bash
pip install -r requirements.txt
```

Esto instalará Tkinter (en la mayoría de sistemas ya viene incluido) y PyInstaller para crear ejecutables.

## Uso de Makefile y entorno virtual

Puedes usar el Makefile para automatizar la creación del entorno virtual, instalación de dependencias y ejecución del juego:

- Crear entorno virtual e instalar dependencias:
  ```bash
  make venv
  ```
- Ejecutar el juego:
  ```bash
  make run
  ```
- Generar el ejecutable:
  ```bash
  make build-exe
  ```
- Limpiar archivos generados:
  ```bash
  make clean
  ```

**Nota:**
- `tkinter` no se instala por pip, ya que viene incluido con la mayoría de instalaciones de Python. Si tienes problemas, instala el paquete `python3-tk` desde tu gestor de paquetes del sistema (por ejemplo, `sudo apt install python3-tk` en Ubuntu, o asegúrate de tenerlo en Mac/Windows).

## Instalación de Tkinter según tu sistema operativo

- **Linux (Debian/Ubuntu):**
  ```bash
  sudo apt-get install python3-tk
  ```
- **Linux (Fedora/RedHat):**
  ```bash
  sudo dnf install python3-tkinter
  ```
- **MacOS:**
  - Si usas Python de python.org, normalmente ya viene incluido.
  - Si usas Homebrew:
    ```bash
    brew install python-tk
    ```
  - Si tienes problemas, descarga e instala Python desde [python.org](https://www.python.org/downloads/).
- **Windows:**
  - Tkinter viene incluido con la mayoría de instalaciones de Python para Windows.
  - Si tienes problemas, descarga e instala Python desde [python.org](https://www.python.org/downloads/).

**Nota:**
- No incluyas `tkinter` en `requirements.txt`, ya que no se instala con pip.