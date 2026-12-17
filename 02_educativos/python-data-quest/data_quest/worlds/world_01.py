import ast
from typing import Any
from data_quest.engine.models import Challenge, World

def validate_m1_ch01(code: str, env: dict[str, Any], stdout: str) -> tuple[bool, str]:
    required_vars = {
        "servidor_nombre": str,
        "nucleos_activos": int,
        "frecuencia_ghz": float,
        "en_linea": bool,
        "sistema_operativo": str
    }
    for var_name, expected_type in required_vars.items():
        if var_name not in env:
            return False, f"Falta definir la variable '{var_name}'."
        val = env[var_name]
        if not isinstance(val, expected_type):
            return False, (
                f"La variable '{var_name}' debe ser de tipo '{expected_type.__name__}', "
                f"pero se detectó '{type(val).__name__}' con valor {repr(val)}."
            )
        if expected_type == bool and val is not True:
            return False, "La variable 'en_linea' debe tener el valor booleano True."

    return True, (
        "¡Excelente! Inicializaste correctamente los tipos primitivos (str, int, float, bool) "
        "del servidor sin incurrir en coerción implícita."
    )

def validate_m1_ch02(code: str, env: dict[str, Any], stdout: str) -> tuple[bool, str]:
    # Verificar operaciones
    if "//" not in code:
        return False, "Debes utilizar el operador de división entera '//' para repartir la carga."
    if "%" not in code:
        return False, "Debes utilizar el operador de módulo '%' para calcular la energía residual."

    reqs = ["sensor_a", "sensor_b", "energia_total", "carga_por_condensador", "energia_residual"]
    for r in reqs:
        if r not in env:
            return False, f"Falta calcular o definir la variable '{r}'."

    if not isinstance(env["sensor_a"], int):
        return False, "sensor_a debe ser convertido a tipo entero (int)."
    if not isinstance(env["sensor_b"], float):
        return False, "sensor_b debe ser convertido a tipo decimal (float)."

    if env["sensor_a"] != 450:
        return False, f"sensor_a debe valer 450, pero obtuviste {env['sensor_a']}."
    if env["sensor_b"] != 12.75:
        return False, f"sensor_b debe valer 12.75, pero obtuviste {env['sensor_b']}."

    expected_total = 450 + 12.75
    if abs(env["energia_total"] - expected_total) > 0.001:
        return False, f"energia_total calculada erróneamente. Esperado: {expected_total}, obtenido: {env['energia_total']}."

    # Repartir la parte entera de sensor_a entre 3
    if env["carga_por_condensador"] != (450 // 3):
        return False, f"carga_por_condensador debe ser sensor_a // 3 ({450 // 3}), pero obtuviste {env['carga_por_condensador']}."
    if env["energia_residual"] != (450 % 3):
        return False, f"energia_residual debe ser sensor_a % 3 ({450 % 3}), pero obtuviste {env['energia_residual']}."

    return True, (
        "¡Dominio de Aritmética y Casting comprobado! "
        "Separaste claramente la división entera (//) de la división exacta y el residuo (%)."
    )

def validate_m1_ch03(code: str, env: dict[str, Any], stdout: str) -> tuple[bool, str]:
    if "f\"" not in code and "f'" not in code:
        return False, "Debes formatear la cadena usando F-Strings modernas (f\"...\")."

    if "reporte_financiero" not in env:
        return False, "Falta definir la variable 'reporte_financiero'."

    reporte = env["reporte_financiero"]
    if not isinstance(reporte, str):
        return False, "'reporte_financiero' debe ser un string."

    esperado = "Costo Proyectado: S/. 19,375.00"
    if reporte.strip() != esperado:
        return False, (
            f"El formato del reporte no coincide.\n"
            f"Esperado: '{esperado}'\n"
            f"Obtenido: '{reporte}'\n"
            f"Pista: Recuerda usar el modificador de formato ':,.2f' dentro de la expresión."
        )

    return True, (
        "¡Impecable! Aplicaste el formateo numérico formal de la base de conocimiento "
        "con separador de miles y dos decimales (:,.2f)."
    )

def validate_m1_boss(code: str, env: dict[str, Any], stdout: str) -> tuple[bool, str]:
    required = ["calor_disipado", "alerta_critica", "calor_redondeado"]
    for r in required:
        if r not in env:
            return False, f"Falta calcular '{r}' en los controles del reactor."

    # Fórmula: ((14 ** 2) * 3.5) / (7.0 + 5.0) = (196 * 3.5) / 12.0 = 686 / 12 = 57.166666...
    expected_calor = ((14 ** 2) * 3.5) / (7.0 + 5.0)
    if abs(env["calor_disipado"] - expected_calor) > 0.01:
        return False, (
            f"El cálculo de disipación de calor es incorrecto. "
            f"Esperado aprox {expected_calor:.4f}, obtenido {env['calor_disipado']}."
        )

    if env["alerta_critica"] is not True:
        return False, "La variable 'alerta_critica' debe ser True, ya que 57.17 > 50.0."

    if env["calor_redondeado"] != round(expected_calor, 2):
        return False, (
            f"'calor_redondeado' debe ser {round(expected_calor, 2)}, "
            f"pero se obtuvo {env['calor_redondeado']}."
        )

    return True, (
        "🔥 ¡VICTORIA TOTAL CONTRA EL REACTOR! 🔥\n"
        "Has neutralizado la sobrecarga térmica calculando con precisión la fórmula de potencia cuadrática, "
        "precedencia de operadores y banderas booleanas de seguridad."
    )

WORLD_01 = World(
    world_id="M1",
    number=1,
    title="El Terminal Olvidado",
    week_mapped="Semana 01: Entorno de Ejecución, Variables Primitivas y Tipado",
    lore=(
        "Despiertas en la bahía de control de la Estación Espacial Nexus-01. Los monitores parpadean "
        "en ámbar. El sistema operativo ha reiniciado a su shell base. Para evitar la despresurización, "
        "debes restaurar los módulos de hardware, convertir las lecturas de telemetría y formatear "
        "los reportes de energía antes de que el reactor central colapse."
    ),
    challenges=[
        Challenge(
            challenge_id="M1_CH01",
            title="Misión 1.1: El Pulso del Servidor",
            objective="Declarar e inicializar las 5 variables maestras de configuración con sus tipos exactos.",
            business_analogy=(
                "En analítica en la nube, antes de procesar datos debes inspeccionar y registrar la infraestructura "
                "del clúster (nombres de nodos, cores disponibles y estado de salud)."
            ),
            gotcha_alert="No uses comillas en números ni booleanos (ej. 'True' es un string, no un bool).",
            starter_code=(
                "# Registra los parámetros del servidor:\n"
                "# - servidor_nombre: str con valor 'Nexus-01'\n"
                "# - nucleos_activos: int con valor 8\n"
                "# - frecuencia_ghz: float con valor 3.65\n"
                "# - en_linea: bool con valor True\n"
                "# - sistema_operativo: str con valor 'Ubuntu Linux 22.04'\n\n"
                "servidor_nombre = None\n"
                "nucleos_activos = None\n"
                "frecuencia_ghz = None\n"
                "en_linea = None\n"
                "sistema_operativo = None\n"
            ),
            hints=[
                "Los strings van entre comillas: 'Nexus-01'",
                "Los enteros no llevan comas ni puntos: 8",
                "Los flotantes llevan punto decimal: 3.65",
                "Los booleanos en Python van con mayúscula inicial: True o False"
            ],
            xp_reward=100,
            validation_function=validate_m1_ch01
        ),
        Challenge(
            challenge_id="M1_CH02",
            title="Misión 1.2: El Conversor de Energía",
            objective="Castear strings de sensores numéricos y calcular la distribución entera y residual.",
            business_analogy=(
                "Las fuentes de datos externas (APIs, logs de texto, CSVs) casi siempre importan números como texto. "
                "Castear explícitamente evita concatenaciones desastrosas como '10' + '10' = '1010'."
            ),
            gotcha_alert="Dividir con '/' siempre retorna float. Para partes enteras exactas debes usar '//' y para residuo '%'.",
            starter_code=(
                "# Lecturas crudas recibidas de los sensores (¡son strings!):\n"
                "sensor_a_raw = '450'\n"
                "sensor_b_raw = '12.75'\n\n"
                "# 1. Convierte sensor_a a int y sensor_b a float:\n"
                "sensor_a = int(sensor_a_raw)\n"
                "sensor_b = None\n\n"
                "# 2. Calcula la suma de energía total:\n"
                "energia_total = None\n\n"
                "# 3. Reparte la carga entera de sensor_a entre 3 condensadores usando '//':\n"
                "carga_por_condensador = None\n\n"
                "# 4. Obtén el remanente de energía residual usando '%':\n"
                "energia_residual = None\n"
            ),
            hints=[
                "Usa float(sensor_b_raw) para convertir decimales.",
                "Usa '//' para la división entera entre 3.",
                "Usa '%' para obtener el residuo de la división entre 3."
            ],
            xp_reward=150,
            validation_function=validate_m1_ch02
        ),
        Challenge(
            challenge_id="M1_CH03",
            title="Misión 1.3: La Consola del Operador",
            objective="Generar una F-string con formateo financiero estándar (S/. y dos decimales con coma de miles).",
            business_analogy=(
                "En reportes gerenciales nunca se presentan números crudos como 19375.0. Se formatea a estándares "
                "financieros formales con separador de miles y precisión a centavos."
            ),
            gotcha_alert="No concatenes con '+'. Usa F-Strings: f'Texto {variable:formato}'.",
            starter_code=(
                "costo_por_kwh = 15.50\n"
                "consumo_mensual = 1250\n\n"
                "# 1. Calcula el costo_total multiplicando ambas variables:\n"
                "costo_total = None\n\n"
                "# 2. Construye reporte_financiero usando f-string con formato ':,.2f':\n"
                "# Debe producir exactamente: 'Costo Proyectado: S/. 19,375.00'\n"
                "reporte_financiero = None\n"
            ),
            hints=[
                "costo_total = costo_por_kwh * consumo_mensual",
                "Dentro del f-string: {costo_total:,.2f}"
            ],
            xp_reward=150,
            validation_function=validate_m1_ch03
        ),
        Challenge(
            challenge_id="M1_BOSS",
            title="BOSS FIGHT 1: Sobrecarga en el Reactor Central",
            objective="Resolver la fórmula de disipación de calor cuadrática y activar la bandera de alerta.",
            business_analogy=(
                "Cálculo de riesgo financiero o de ingeniería donde la precedencia de operadores determina "
                "si el sistema activa una parada de emergencia preventiva."
            ),
            gotcha_alert="Cuidado con los paréntesis: la suma en el denominador debe evaluarse antes de la división.",
            starter_code=(
                "# Parámetros críticos del núcleo:\n"
                "potencia_mw = 14\n"
                "factor_tiempo = 3.5\n"
                "resistencia_termica = 7.0\n\n"
                "# 1. Calcula calor_disipado con la fórmula:\n"
                "#    ((potencia_mw ** 2) * factor_tiempo) / (resistencia_termica + 5.0)\n"
                "calor_disipado = None\n\n"
                "# 2. Determina si 'alerta_critica' es True (cuando calor_disipado > 50.0):\n"
                "alerta_critica = None\n\n"
                "# 3. Guarda en 'calor_redondeado' el valor con 2 decimales usando round(..., 2):\n"
                "calor_redondeado = None\n"
            ),
            hints=[
                "Usa ** 2 para elevar al cuadrado.",
                "Protege el denominador con paréntesis: (resistencia_termica + 5.0)",
                "alerta_critica = calor_disipado > 50.0",
                "calor_redondeado = round(calor_disipado, 2)"
            ],
            xp_reward=300,
            is_boss=True,
            validation_function=validate_m1_boss
        )
    ]
)
