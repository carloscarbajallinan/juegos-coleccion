# Python Data Quest: The MCDN Chronicles 🚀
> **El juego de rol interactivo para dominar la programación en Python y la Ciencia de Datos (MCDN - Universidad de Lima)**

## 🎮 ¿Qué es Python Data Quest?
Es un juego educativo donde la **mecánica central es escribir código real de Python**. A través de 10 mundos temáticos alineados con las 10 semanas de la Maestría en Ciencia de Datos, Carlos asume el rol de un **Arquitecto de Sistemas y Científico de Datos** que debe reparar la infraestructura de una estación orbital caída mediante la algoritmia y el análisis de datos.

---

## 🗺️ Mapa de los 10 Mundos

| Mundo | Título | Semana MCDN | Hito Pedagógico |
| :---: | :--- | :---: | :--- |
| **Mundo 1** | **El Despertar del Núcleo** | Semana 01 | Variables primitivas, operaciones aritméticas y F-strings |
| **Mundo 2** | **Las Puertas Lógicas** | Semana 02 | Álgebra booleana, condicionales jerárquicos y bucles (for/while) |
| **Mundo 3** | **La Forja de Datos** | Semana 03 | Listas, tuplas, diccionarios, sets y funciones con docstrings |
| **Mundo 4** | **Los Autómatas del Sistema** | Semana 04 | POO (clases, self, métodos) y manejo defensivo de excepciones |
| **Mundo 5** | **El Gran Grimorio** | Semana 05 | Manipulación con Pandas (Series, DataFrames, `.loc`/`.iloc`) |
| **Mundo 6** | **El Valle Purificador** | Semana 06 | Limpieza de datos sucios (coma decimal, duplicados, nulos, outliers) |
| **Mundo 7** | **La Unión de Reinos** | Semana 07 | Fusión relacional (`pd.merge`, `pd.concat`) y gráficos analíticos |
| **Mundo 8** | **La Línea de Ensamblaje** | Semana 08 | Pipelines reproducibles con Scikit-Learn y FunctionTransformer |
| **Mundo 9** | **La Antena Dimensional** | Semana 09 | Conexión con APIs REST (BCRP, endpoints JSON, timeouts) |
| **Mundo 10** | **El Rastreador Cibernético** | Semana 10 | Web scraping ético (BeautifulSoup) y serialización Parquet |

---

## 🕹️ Cómo Jugar

Puedes jugar de dos maneras según tu preferencia:

### Modo 1: Terminal Ciberpunk Interactiva (Recomendado para velocidad)
```powershell
python play_terminal.py
```
O simplemente:
```powershell
python play.py
```

### Modo 2: Interfaz Gráfica Moderna (GUI Dark Mode con CustomTkinter)
```powershell
python play_gui.py
```

---

## 💡 Mecánica de Validación
Cada reto incluye:
1. **Contexto de la Misión & Teoría de Negocio**: Explicación conceptual clara con analogías del mundo real.
2. **Plantilla de Código**: Espacio de trabajo inicial para Carlos.
3. **Validador de Código en Vivo**:
   - Inspección sintáctica y de buenas prácticas con `ast`.
   - Evaluación contra baterías de pruebas unitarias.
   - Detección preventiva de "La Trampa Común" con feedback motivador.
4. **Sistema de Recompensas**: Ganancia de XP, niveles, monedas de energía y guardado automático de progreso.
