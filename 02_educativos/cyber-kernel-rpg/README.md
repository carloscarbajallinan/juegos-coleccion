# CyberKernel: Protocolo Python [Master Arcade Suite] ⚡🎮

Videojuego RPG Cyberpunk desarrollado en **Python & Pygame** diseñado para dominar los **Fundamentos de Programación** a nivel de Maestría.

El proyecto implementa **4 versiones completas e independientes en paralelo**, cada una con una lógica y dinámica de juego única, unificadas bajo un **Lanzador Central Arcade** y una base de datos local en **SQLite (`cyberkernel.db`)**.

---

## 🕹️ Las 4 Versiones del Juego

| Versión | Archivo Ejecutable | Dinámica & Mecánica de Juego |
| :--- | :--- | :--- |
| **1. PyDeck** | `version_cards.py` | **Code Deckbuilder (Cartas)**: Gastas ciclos de CPU para jugar cartas que representan sintaxis y estructuras de Python (`for`, `list comprehension`, `try/except`, `lambda`, `dict`). Haces combos para destruir Daemons antes de que saturen tu RAM. |
| **2. PyCombat** | `version_battles.py` | **Duelos Tácticos & Tracebacks (Peleas)**: RPG por turnos con consola interactiva en tiempo real. Escribes y ejecutas código Python para dañar a los jefes. Si tu código falla, sufres el **contraataque pedagógico del Traceback** (`TypeError`, `ZeroDivisionError`, `IndexError`, etc.). |
| **3. CyberInfiltration** | `version_hacker.py` | **Terminal Hacker & Red de Nodos (Hacking)**: Topología interactiva de servidores. Usas comandos de terminal (`scan`, `cat`, `inject <código>`, `connect`) para auditar puertos y vulnerar firewalls hasta alcanzar el servidor Root. |
| **4. AlgoDungeon** | `version_dungeon.py` | **Laberinto de Bugs & Algoritmos (Dungeon Crawler 2D)**: Controlas físicamente a Cipher con flechas o WASD en una cuadrícula. Recolectas estructuras de datos y abres compuertas desactivando acertijos algorítmicos contrarreloj. |

---

## 🚀 Cómo Jugar en tu Computadora

Abre tu terminal (PowerShell o CMD) en la carpeta del proyecto:

```powershell
cd C:\Users\LENOVO\.gemini\antigravity\scratch\cyber_kernel_rpg
```

### Opción A: Lanzador Central (Recomendado)
Abre la suite completa para elegir cualquiera de los 4 juegos con un clic o con las teclas `1`, `2`, `3` o `4`:
```powershell
python main.py
```

### Opción B: Ejecutar una Versión Específica Directamente
- Para jugar **PyDeck (Cartas)**:
  ```powershell
  python version_cards.py
  ```
- Para jugar **PyCombat (Duelos & Tracebacks)**:
  ```powershell
  python version_battles.py
  ```
- Para jugar **CyberInfiltration (Terminal Hacker)**:
  ```powershell
  python version_hacker.py
  ```
- Para jugar **AlgoDungeon (Laberinto 2D)**:
  ```powershell
  python version_dungeon.py
  ```

---

## ⌨️ Controles Principales

- **PyDeck**:
  - Teclas `1`, `2`, `3`, `4` o Clic del ratón sobre la carta: Jugar carta.
  - Barra Espaciadora o botón `FIN TURNO`: Pasar turno al enemigo.
  - Tecla `R`: Reintentar tras victoria/derrota.
  - `ESC`: Volver / Salir.

- **PyCombat**:
  - Escribir en la consola: Teclado directo, Enter (nueva línea), Tab (indentar 4 espacios), Flechas de dirección.
  - `Ctrl + Enter` o clic en `COMPILAR Y ATACAR`: Evalúa tu código en el sandbox.
  - `ESC`: Volver / Salir.

- **CyberInfiltration**:
  - Escribir comandos en el prompt: `help`, `scan`, `cat`, `inject <código>`, `connect NODE_X`, `status`.
  - Clic en los círculos de la red: Conectarse directamente al nodo disponible.

- **AlgoDungeon**:
  - Teclas `WASD` o `Flechas del Teclado`: Mover al personaje por el laberinto.
  - Al chocar con una compuerta: Resolver el acertijo contrarreloj antes de que expire el temporizador.

---

## 🧪 Pruebas Automatizadas
Para verificar la base de datos, el sandbox de ejecución y los renderizadores:
```powershell
python -m unittest tests/test_game_modes.py
python -m unittest tests/test_headless_render.py
```
