"""
Flora Dash - Motor de Analítica, Telemetría y Coach de Rendimiento
Analiza las partidas guardadas en match_history.json y genera métricas, patrones y un Dashboard HTML interactivo.
"""

import os
import sys
import json
from collections import Counter
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MATCH_HISTORY_JSON = os.path.join(BASE_DIR, "match_history.json")
DASHBOARD_HTML = os.path.join(BASE_DIR, "dashboard.html")

def load_data():
    if not os.path.exists(MATCH_HISTORY_JSON):
        return []
    try:
        with open(MATCH_HISTORY_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error al leer match_history.json: {e}")
        return []

def generate_report(data):
    if not data:
        print("\n[!] Aún no hay partidas registradas en el historial.")
        print("    Juega al menos 1 o 2 partidas en 'game.py' para registrar tu telemetría y ver el análisis.\n")
        return

    n_matches = len(data)
    scores = [m.get("score", 0) for m in data]
    flowers = [m.get("flowers_collected", 0) for m in data]
    durations = [m.get("duration_seconds", 0) for m in data]
    speeds = [m.get("max_speed_reached", 1.0) for m in data]
    causes = [m.get("cause_of_death", "Desconocido") for m in data]
    greed_indices = [m.get("greed_index_pct", 0.0) for m in data]
    corner_times = [m.get("corner_stay_pct", 0.0) for m in data]
    center_times = [m.get("center_stay_pct", 0.0) for m in data]
    dashes = [m.get("dashes_used", 0) for m in data]
    dash_kills = [m.get("dashes_successful", 0) for m in data]

    best_score = max(scores)
    avg_score = round(sum(scores) / n_matches, 1)
    avg_flowers = round(sum(flowers) / n_matches, 1)
    avg_duration = round(sum(durations) / n_matches, 1)
    max_speed_overall = max(speeds)
    avg_greed = round(sum(greed_indices) / n_matches, 1)
    avg_corner = round(sum(corner_times) / n_matches, 1)
    avg_center = round(sum(center_times) / n_matches, 1)
    total_dashes = sum(dashes)
    total_kills = sum(dash_kills)
    cause_counter = Counter(causes)
    lethal_enemy = cause_counter.most_common(1)[0][0] if cause_counter else "Ninguno"

    print("\n" + "=" * 65)
    print("      🌸 FLORA DASH - INFORME TELEMÉTRICO Y COACH DE RENDIMIENTO 📊")
    print("=" * 65)
    print(f"• Partidas Analizadas:    {n_matches}")
    print(f"• Récord Absoluto:        {best_score} pts")
    print(f"• Promedio por Partida:   {avg_score} pts ({avg_flowers} flores)")
    print(f"• Tiempo Medio Sobrevivido:{avg_duration} seg")
    print(f"• Velocidad Máxima:       x{max_speed_overall:.2f}")
    print(f"• Enemigo Más Letal:      {lethal_enemy} ({cause_counter[lethal_enemy]} bajas)")
    print("-" * 65)
    print("🔍 AUDITORÍA DE PATRONES DE JUEGO:")
    print(f" 1. Índice de Codicia (Greed Index): {avg_greed}%")
    print("    (% de impactos ocurridos a menos de 75px de una flor)")
    print(f" 2. Síndrome de Esquinas (Cornering): {avg_corner}% del tiempo")
    print(f" 3. Dominio del Centro (Center Dominance): {avg_center}% del tiempo")
    print(f" 4. Economía del Turbo Dash: {total_dashes} usados ({total_kills} colisiones ventajosas)")
    print("-" * 65)
    print("💡 3 CONSEJOS TÁCTICOS BASADOS EN TUS DATOS:")

    # Dynamic Coaching Advice
    if avg_greed > 40:
        print(" ⚠️ [CONTROL INHIBITORIO] Tu índice de codicia es alto. Sueles abalanzarte")
        print("    sobre flores sin calcular la trayectoria de las rocas. Recuerda:")
        print("    'Las flores no se escapan, pero las rocas no perdonan'. Deja pasar flores peligrosas.")
    else:
        print("  ✓ [BUENA PACIENCIA] Tienes un índice de codicia bajo. Sabes renunciar")
        print("    a flores de alto riesgo para priorizar la supervivencia.")

    if avg_corner > 25:
        print(" ⚠️ [POSICIONAMIENTO] Pasas demasiado tiempo en las esquinas. En la esquina")
        print("    tus opciones de escape se reducen a 90°. Vuelve siempre al tercio central.")
    else:
        print("  ✓ [ESPACIO SEGURO] Mantienes un buen control del centro del campo (360° de maniobra).")

    if total_dashes < n_matches * 1.5:
        print(" ⚠️ [USO DE RECURSOS] Estás infrautilizando el Turbo Dash (Espacio).")
        print("    Recuerda que durante el Dash eres INVULNERABLE y destruyes los obstáculos.")
    else:
        print("  ✓ [BUEN TIMING DE DASH] Empleas el Dash como recurso activo defensivo y ofensivo.")

    print("=" * 65)

    # Build Interactive HTML Dashboard
    generate_html_dashboard(data, {
        "n_matches": n_matches,
        "best_score": best_score,
        "avg_score": avg_score,
        "avg_duration": avg_duration,
        "max_speed": max_speed_overall,
        "lethal_enemy": lethal_enemy,
        "cause_counter": dict(cause_counter),
        "avg_greed": avg_greed,
        "avg_corner": avg_corner,
        "avg_center": avg_center,
        "total_dashes": total_dashes
    })

def generate_html_dashboard(history, stats):
    # Prepare chart data
    labels = [f"P#{i+1}" for i in range(len(history))]
    scores = [h.get("score", 0) for h in history]
    speeds = [h.get("max_speed_reached", 1.0) for h in history]
    causes_labels = list(stats["cause_counter"].keys())
    causes_values = list(stats["cause_counter"].values())

    html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Flora Dash - Dashboard de Telemetría</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;800&display=swap" rel="stylesheet">
  <style>
    body {{ font-family: 'Outfit', sans-serif; }}
  </style>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen p-6 antialiased">
  <div class="max-w-6xl mx-auto space-y-6">
    
    <!-- Header -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
      <div>
        <h1 class="text-3xl font-extrabold bg-gradient-to-r from-emerald-400 via-teal-300 to-cyan-400 bg-clip-text text-transparent">
          🌸 Flora Dash | Telemetría & Coaching Táctico
        </h1>
        <p class="text-slate-400 text-sm mt-1">
          Análisis cuantitativo de reflejos, sesgos espaciales y toma de decisiones en tiempo real.
        </p>
      </div>
      <div class="flex items-center gap-2">
        <span class="inline-flex items-center px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
          ● Sesión Activa
        </span>
        <button onclick="location.reload()" class="px-3 py-1.5 text-xs bg-slate-800 hover:bg-slate-700 rounded-lg border border-slate-700 transition">
          🔄 Actualizar
        </button>
      </div>
    </div>

    <!-- KPI Grid -->
    <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
      <div class="bg-slate-900/80 border border-slate-800 p-4 rounded-2xl shadow-sm">
        <div class="text-xs uppercase font-semibold text-slate-400 tracking-wider">Récord Personal</div>
        <div class="text-3xl font-black text-amber-400 mt-1">{stats['best_score']} <span class="text-sm font-normal text-slate-400">pts</span></div>
        <div class="text-xs text-slate-500 mt-1">Promedio: {stats['avg_score']} pts</div>
      </div>
      
      <div class="bg-slate-900/80 border border-slate-800 p-4 rounded-2xl shadow-sm">
        <div class="text-xs uppercase font-semibold text-slate-400 tracking-wider">Partidas Auditadas</div>
        <div class="text-3xl font-black text-emerald-400 mt-1">{stats['n_matches']}</div>
        <div class="text-xs text-slate-500 mt-1">Sobrevivencia media: {stats['avg_duration']}s</div>
      </div>

      <div class="bg-slate-900/80 border border-slate-800 p-4 rounded-2xl shadow-sm">
        <div class="text-xs uppercase font-semibold text-slate-400 tracking-wider">Índice de Codicia</div>
        <div class="text-3xl font-black {'text-rose-400' if stats['avg_greed'] > 40 else 'text-cyan-400'} mt-1">{stats['avg_greed']}%</div>
        <div class="text-xs text-slate-500 mt-1">Muertes buscando flores arriesgadas</div>
      </div>

      <div class="bg-slate-900/80 border border-slate-800 p-4 rounded-2xl shadow-sm">
        <div class="text-xs uppercase font-semibold text-slate-400 tracking-wider">Némesis Principal</div>
        <div class="text-2xl font-black text-rose-400 mt-1 truncate">{stats['lethal_enemy']}</div>
        <div class="text-xs text-slate-500 mt-1">Causa del mayor % de bajas</div>
      </div>
    </div>

    <!-- Charts Row -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <!-- Progression Chart -->
      <div class="md:col-span-2 bg-slate-900/80 border border-slate-800 p-5 rounded-2xl">
        <h2 class="text-sm font-bold uppercase tracking-wider text-slate-300 mb-4">Curva de Rendimiento (Puntuación por Partida)</h2>
        <div class="h-64">
          <canvas id="scoreChart"></canvas>
        </div>
      </div>

      <!-- Death Cause Donut -->
      <div class="bg-slate-900/80 border border-slate-800 p-5 rounded-2xl flex flex-col justify-between">
        <h2 class="text-sm font-bold uppercase tracking-wider text-slate-300 mb-4">Distribución de Peligros Mortales</h2>
        <div class="h-64 flex items-center justify-center">
          <canvas id="deathChart"></canvas>
        </div>
      </div>
    </div>

    <!-- Cognitive Diagnostics Card -->
    <div class="bg-slate-900/90 border border-slate-800 p-6 rounded-2xl space-y-4">
      <h2 class="text-base font-bold text-slate-200 flex items-center gap-2">
        <span>🧠</span> Diagnóstico de Habilidades & Neuro-Agilidad
      </h2>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
        <div class="bg-slate-800/50 p-4 rounded-xl border border-slate-700/60">
          <div class="font-bold text-emerald-400 mb-1">1. Seguimiento Visual Múltiple</div>
          <p class="text-slate-300 text-xs leading-relaxed">
            Tu cerebro monitoriza entre 4 y 8 proyectiles a velocidades de hasta x{stats['max_speed']:.1f}. Entrena la visión periférica y la predicción vectorial de colisiones.
          </p>
        </div>
        <div class="bg-slate-800/50 p-4 rounded-xl border border-slate-700/60">
          <div class="font-bold text-amber-400 mb-1">2. Control Inhibitorio (Anti-FOMO)</div>
          <p class="text-slate-300 text-xs leading-relaxed">
            Tu índice de codicia es de {stats['avg_greed']}%. Un control inhibitorio entrenado frena el impulso automático de ir tras el premio si la ruta de escape está cortada.
          </p>
        </div>
        <div class="bg-slate-800/50 p-4 rounded-xl border border-slate-700/60">
          <div class="font-bold text-cyan-400 mb-1">3. Conciencia Espacial y Escape</div>
          <p class="text-slate-300 text-xs leading-relaxed">
            Pasas {stats['avg_center']}% en el centro y {stats['avg_corner']}% en las esquinas. Dominar el centro garantiza 360° de vectores de evasión.
          </p>
        </div>
      </div>
    </div>

    <!-- Match History Table -->
    <div class="bg-slate-900/80 border border-slate-800 p-5 rounded-2xl overflow-hidden">
      <h2 class="text-sm font-bold uppercase tracking-wider text-slate-300 mb-4">Registro Histórico Detallado</h2>
      <div class="overflow-x-auto">
        <table class="w-full text-left text-xs text-slate-300">
          <thead class="bg-slate-800/60 text-slate-400 uppercase font-semibold">
            <tr>
              <th class="p-3">#</th>
              <th class="p-3">Fecha</th>
              <th class="p-3">Puntaje</th>
              <th class="p-3">Flores</th>
              <th class="p-3">Velocidad</th>
              <th class="p-3">Dashes</th>
              <th class="p-3">Causa Muerte</th>
              <th class="p-3">Codicia</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-800">
            {''.join([f'''
            <tr class="hover:bg-slate-800/40">
              <td class="p-3 font-mono text-slate-400">{i+1}</td>
              <td class="p-3 text-slate-400">{m.get('timestamp', '')[:16].replace('T', ' ')}</td>
              <td class="p-3 font-bold text-amber-400">{m.get('score', 0)}</td>
              <td class="p-3 text-pink-400">🌸 {m.get('flowers_collected', 0)}</td>
              <td class="p-3 text-orange-400">x{m.get('max_speed_reached', 1.0):.1f}</td>
              <td class="p-3 text-cyan-400">{m.get('dashes_used', 0)}</td>
              <td class="p-3 text-rose-400 font-medium">{m.get('cause_of_death', '-')}</td>
              <td class="p-3">{m.get('greed_index_pct', 0)}%</td>
            </tr>
            ''' for i, m in enumerate(reversed(history[:15]))])}
          </tbody>
        </table>
      </div>
    </div>

  </div>

  <script>
    const scoreCtx = document.getElementById('scoreChart').getContext('2d');
    new Chart(scoreCtx, {{
      type: 'line',
      data: {{
        labels: {json.dumps(labels)},
        datasets: [{{
          label: 'Puntos',
          data: {json.dumps(scores)},
          borderColor: '#10b981',
          backgroundColor: 'rgba(16, 185, 129, 0.1)',
          fill: true,
          tension: 0.35,
          pointRadius: 4,
          pointBackgroundColor: '#34d399'
        }}]
      }},
      options: {{
        responsive: true,
        maintainAspectRatio: false,
        plugins: {{ legend: {{ display: false }} }},
        scales: {{
          x: {{ grid: {{ color: 'rgba(255,255,255,0.05)' }}, ticks: {{ color: '#94a3b8' }} }},
          y: {{ grid: {{ color: 'rgba(255,255,255,0.05)' }}, ticks: {{ color: '#94a3b8' }} }}
        }}
      }}
    }});

    const deathCtx = document.getElementById('deathChart').getContext('2d');
    new Chart(deathCtx, {{
      type: 'doughnut',
      data: {{
        labels: {json.dumps(causes_labels)},
        datasets: [{{
          data: {json.dumps(causes_values)},
          backgroundColor: ['#ef4444', '#a855f7', '#f59e0b', '#06b6d4'],
          borderWidth: 0
        }}]
      }},
      options: {{
        responsive: true,
        maintainAspectRatio: false,
        plugins: {{ legend: {{ position: 'bottom', labels: {{ color: '#cbd5e1', font: {{ size: 11 }} }} }} }}
      }}
    }});
  </script>
</body>
</html>
"""
    try:
        with open(DASHBOARD_HTML, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"\n[+] Dashboard visual interactivo generado en:\n    {DASHBOARD_HTML}")
    except Exception as e:
        print(f"Error generando dashboard: {e}")

if __name__ == "__main__":
    matches = load_data()
    generate_report(matches)
