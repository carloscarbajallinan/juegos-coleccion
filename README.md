# Colección de Juegos — Proyecto Maestro

Repositorio centralizado que agrupa todos los juegos y prototipos lúdicos desarrollados en el ecosistema Antigravity, organizados por categoría para facilitar su clasificación, mantenimiento, despliegue web y la creación de nuevas entregas.

---

## Estructura del Proyecto

```text
juegos-coleccion/
├── README.md                  # Especificación completa: qué hace y qué busca lograr cada juego
├── CATALOGO_JUEGOS.json       # Catálogo estructurado (12 juegos en 3 categorías)
├── 01_sencillos_html/         # Juegos web ligeros, arcade HTML5 y experiencias creativas/botánicas
├── 02_educativos/             # Suites de aprendizaje (lectura, Python, Ciencia de Datos)
└── 03_antiestres/             # Experiencias interactivas relajantes y de bienestar
```

---

## 1. Sencillos / HTML (`01_sencillos_html/` — 8 juegos)

### 1.1. Winnie Pooh: Día de Volumen (`winnie-pooh-gym/`)
* **Tecnología:** HTML5 Canvas, SVG, Tailwind CSS, Vanilla JavaScript (archivo único).
* **Estado:** Completo / Jugable.
* **Qué hace:** Colección de 3 minijuegos temáticos de gimnasio y alimentación en una sola app web con pestañas:
  1. *Día de Volumen (Arcade Catch):* Atrapa alimentos y ejercicio (+músculo, +grasa, +azúcar) esquivando distractores/vicios hasta llegar a 1000 kg.
  2. *Hip Thrust PR Challenge:* Simulador frontal SVG donde ajustas discos de 45 lb por lado y pulsas Espacio/clic contra la gravedad para completar 5 repeticiones antes de que acabe el tiempo (con *Modo Miel x2* y penalización aleatoria de diabetes).
  3. *Modo Snake / Arena:* Arena top-down con movimiento en 8 direcciones, cola de tarros de miel, enemigos perseguidores y habilidad *Dash*.
  4. *Pestaña Mensaje:* Dedicatoria especial de cumpleaños.
* **Qué se busca lograr:** Regalo interactivo personalizado de cumpleaños que combina humor fitness, mecánicas arcade accesibles en móvil/PC y un mensaje positivo sobre disfrutar el proceso sin obsesionarse con el peso.

### 1.2. Flora Dash (`flora-dash/`)
* **Tecnología:** HTML5 Canvas, CSS, JS (Web Audio API) + Python (Pygame, NumPy).
* **Estado:** Completo / Jugable (versión web autónoma y versión escritorio Pygame con analítica).
* **Qué hace:** Juego arcade de esquivar y recolectar en 8 direcciones donde controlas un conejito botánico que recoge flores silvestres (+10 pts y +4.5% de velocidad) y Loto Dorado (+50 pts y vida extra), esquivando rocas, zarzas y avispones con la habilidad *Turbo Dash* (invulnerabilidad y destrucción de obstáculos).
* **Qué se busca lograr:** Demostrar la portabilidad de un mismo juego arcade entre navegador (cero dependencias) y escritorio Python con telemetría de partidas, sirviendo además como pieza lúdica de marca botánica.

### 1.3. Atelier Floral v1 — Vectorial (`atelier-floral-v1/`)
* **Tecnología:** HTML5, CSS, JavaScript (SVG procedurales) + Node.js.
* **Estado:** Completo / Jugable.
* **Qué hace:** Sandbox creativo de floristería en 2 fases: en la fase 1 compones un ramo arrastrando ilustraciones vectoriales SVG nativas con zoom; en la fase 2 lo envuelves.
* **Qué se busca lograr:** Validar la mecánica de armado libre de ramos en navegador usando gráficos vectoriales ligeros antes de migrar a fotografía real.

### 1.4. Atelier Floral v2 — Fotos Reales (`atelier-floral-v2/`)
* **Tecnología:** HTML5, CSS, JavaScript + Node.js + Sprites PNG.
* **Estado:** Completo / Jugable.
* **Qué hace:** Evolución del armador con sprites fotográficos reales de flores y follaje, generador automático *"Inspiración Bloom"*, envoltorio o florero auto-adaptativo y exportación de la composición final en PNG.
* **Qué se busca lograr:** Convertir la mecánica de juego sandbox en una herramienta interactiva de co-creación para clientes de florería (ADORA), permitiendo diseñar y compartir su ramo ideal.

### 1.5. FlorMatch — Tinder Botánico (`flormatch-tinder/`)
* **Tecnología:** HTML5, CSS, JavaScript + Node.js.
* **Estado:** Completo / Jugable.
* **Qué hace:** Mini-juego de descubrimiento estilo Tinder donde deslizas tarjetas de ramos reales (Like / Pass) para acumular matches en *"Mi Ramo"* y desplegar ficha detallada al tocar.
* **Qué se busca lograr:** Gamificar la exploración de catálogo floral para reducir la fricción de elección del usuario y capturar sus preferencias visuales de forma divertida.

### 1.6. BloomMatch — Flores de Alta Gama (`bloommatch-tinder/`)
* **Tecnología:** HTML5, Tailwind CSS, Vanilla JavaScript (archivo único).
* **Estado:** Completo / Jugable.
* **Qué hace:** Prototipo autónomo estilo Tinder con swipe (Like, Pass, Super Like), pila animada de cartas, filtros por ocasión/color/rosa y cotizador en tiempo real con cierre por WhatsApp.
* **Qué se busca lograr:** Integrar la mecánica lúdica de swipe directamente con un flujo comercial de cotización rápida en un solo archivo HTML desplegable.

### 1.7. Quiz Botánico Atelier (`quiz-botanico-atelier/`)
* **Tecnología:** HTML5, CSS, JavaScript + Node.js (`standalone.html`).
* **Estado:** Completo / Jugable.
* **Qué hace:** Quiz interactivo de personalidad (*"¿Qué ramo de flores refleja tu esencia?"*) que evalúa preferencias de estilo de vida y calcula un perfil cromático-botánico para revelar un ramo de autor acorde.
* **Qué se busca lograr:** Guiar al usuario indeciso hacia una recomendación emocional personalizada mediante narrativa y preguntas de afinidad.

### 1.8. Atelier Botanique — Test (`quiz-botanique-widget/`)
* **Tecnología:** HTML5, Tailwind CSS, Vanilla JavaScript (imágenes embebidas en Base64).
* **Estado:** Completo / Jugable.
* **Qué hace:** Widget autocontenido de 10 preguntas con opciones ciegas (sin pistas de color), motor de ponderación 70/30 (color dominante/acento) y barra de espectro cromático.
* **Qué se busca lograr:** Eliminar el sesgo de elección directa de color en el quiz floral, logrando recomendaciones más auténticas y portables en un único archivo HTML sin assets externos.

---

## 2. Educativos (`02_educativos/` — 3 juegos)

### 2.1. NeuroLectura Arcade 11 (`neurolectura-arcade-11/`)
* **Tecnología:** HTML5, Tailwind CSS, Web Speech API, Web Audio API + Python (`desktop_app.py`).
* **Estado:** Completo / Jugable.
* **Qué hace:** Suite educativa de **30 microjuegos** multisensoriales organizados en 5 pilares (conciencia fonológica, discriminación visual de letras espejo `b/d/p/q`, correspondencia grafema-fonema, memoria silábica y rastreo/fluidez lectora), con 3 niveles de dificultad, tutoriales animados, síntesis de voz en español y registro de telemetría en CSV/JSON.
* **Qué se busca lograr:** Apoyar la intervención lectora y el entrenamiento cognitivo en niños (~11 años) con dificultades de procesamiento visual/dislexia mediante sesiones cortas, lúdicas y medibles.

### 2.2. CyberKernel: Protocolo Python (`cyber-kernel-rpg/`)
* **Tecnología:** Python 3, Pygame, SQLite, AST CodeEvaluator.
* **Estado:** Completo / Jugable (incluye lanzador central `main.py`, DB y tests unitarios).
* **Qué hace:** Suite RPG cyberpunk con **4 modos independientes**: *PyDeck* (deckbuilder de cartas de sintaxis Python), *PyCombat* (duelos por turnos escribiendo código real en vivo con contraataques pedagógicos de Tracebacks), *CyberInfiltration* (terminal hacker/red de nodos) y *AlgoDungeon* (dungeon crawler 2D con acertijos).
* **Qué se busca lograr:** Enseñar Fundamentos de Programación en Python (nivel maestría/introductorio) transformando errores de sintaxis y lógica en mecánicas de combate y exploración.

### 2.3. Python Data Quest: The MCDN Chronicles (`python-data-quest/`)
* **Tecnología:** Python, CustomTkinter (GUI), Terminal CLI, AST CodeValidator.
* **Estado:** Prototipo Jugable / Parcial (**Mundos 1 y 2 completos**; Mundos 3 al 10 en estado *stub* `"Mundo en desarrollo"`).
* **Qué hace:** RPG educativo de Ciencia de Datos donde reparas una estación orbital escribiendo código Python real validado por AST, con narrativa de negocio, sistema de pistas, recompensas de XP y modos gráfico y de consola.
* **Qué se busca lograr:** Alinear el aprendizaje práctico de Python para Ciencia de Datos (MCDN) con una progresión narrativa de 10 mundos equivalentes a las semanas del curso.

---

## 3. Antiestrés (`03_antiestres/` — 1 juego)

### 3.1. Winnie the Pooh & Sus Amigos (`winnie-pooh-gift/`)
* **Tecnología:** Python, Tkinter / CustomTkinter, Pillow, Pygame Mixer + Winsound.
* **Estado:** Completo / Jugable *(los binarios `.exe` compilados se conservan en la ruta local original para mantener ligero el repositorio)*.
* **Qué hace:** Experiencia interactiva relajante estilo libro de cuentos ilustrado: apertura animada de regalo con partículas, 7 personajes interactivos con 4 a 6 poses reactivas al clic, 6 escenarios intercambiables, 3 pistas musicales relajantes (celesta, lofi, campanillas), carta secreta y Modo Estudio de Derecho con consejos filosóficos.
* **Qué se busca lograr:** Brindar un espacio digital cálido, reconfortante y libre de presión para reducir el estrés diario y acompañar sesiones de estudio.
