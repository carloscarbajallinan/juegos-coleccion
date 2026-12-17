import ast
from typing import Any
from data_quest.engine.models import Challenge, World

def validate_m2_ch01(code: str, env: dict[str, Any], stdout: str) -> tuple[bool, str]:
    if "verificar_acceso" not in env:
        return False, "Falta definir la función 'verificar_acceso'."

    fn = env["verificar_acceso"]
    if not callable(fn):
        return False, "'verificar_acceso' debe ser una función ejecutable."

    # Test cases: (nivel, token, bloqueado, superadmin) -> expected
    test_cases = [
        ((4, True, False, False), True),    # Nivel >= 3 y token ok
        ((2, True, False, False), False),   # Nivel bajo
        ((5, False, False, False), False),  # Sin token
        ((5, True, True, False), False),    # Sistema bloqueado
        ((1, False, True, True), True),     # Superadmin ignora bloqueos
        ((3, True, False, False), True),    # Nivel exacto 3
    ]

    for args, expected in test_cases:
        res = fn(*args)
        if res != expected:
            return False, (
                f"Fallo en caso de prueba verificar_acceso{args}.\n"
                f"Se esperaba {expected}, pero tu función devolvió {res}.\n"
                f"Revisa la agrupación de operadores 'and', 'or', 'not'."
            )

    return True, (
        "¡Excelente lógica booleana! Tu función evalúa con precisión el cortocircuito y "
        "la precedencia entre compuertas lógicas (AND tiene precedencia sobre OR)."
    )

def validate_m2_ch02(code: str, env: dict[str, Any], stdout: str) -> tuple[bool, str]:
    if "if" not in code or "elif" not in code or "else" not in code:
        return False, "Debes estructurar tu decisión usando una jerarquía completa 'if / elif / else'."

    if "calcular_tarifa_envio" not in env:
        return False, "Falta definir la función 'calcular_tarifa_envio'."

    fn = env["calcular_tarifa_envio"]
    if not callable(fn):
        return False, "'calcular_tarifa_envio' debe ser una función."

    # Casos de prueba:
    # >= 200 -> (0.0, "Envío Gratis Premium")
    # >= 100 y vip -> (0.0, "Envío Gratis Premium")
    # >= 100 no vip -> (10.0, "Tarifa Reducida")
    # < 100 -> (20.0, "Tarifa Regular")
    cases = [
        ((250.0, False), (0.0, "Envío Gratis Premium")),
        ((150.0, True), (0.0, "Envío Gratis Premium")),
        ((150.0, False), (10.0, "Tarifa Reducida")),
        ((80.0, True), (20.0, "Tarifa Regular")),
        ((80.0, False), (20.0, "Tarifa Regular")),
    ]

    for (monto, vip), expected in cases:
        result = fn(monto, vip)
        if result != expected:
            return False, (
                f"Para compra de S/. {monto} y VIP={vip}:\n"
                f"Se esperaba {expected}, pero tu función devolvió {result}.\n"
                f"Verifica el orden en las condiciones 'if' y 'elif'."
            )

    return True, (
        "¡Perfecta bifurcación condicional! La jerarquía de tarifas y políticas comerciales "
        "se cumple sin condiciones solapadas ni ramas inalcanzables."
    )

def validate_m2_ch03(code: str, env: dict[str, Any], stdout: str) -> tuple[bool, str]:
    if "for " not in code or "range(" not in code:
        return False, "Debes emplear un bucle 'for' junto a la función 'range()' para la iteración."

    if "proyectar_abastecimiento" not in env:
        return False, "Falta definir la función 'proyectar_abastecimiento'."

    fn = env["proyectar_abastecimiento"]
    if not callable(fn):
        return False, "'proyectar_abastecimiento' debe ser una función."

    # Caso 1: 1000 inicial, 150 incremento, 6 meses -> [1150, 1300, 1450, 1600, 1750, 1900]
    res1 = fn(1000, 150, 6)
    exp1 = [1150, 1300, 1450, 1600, 1750, 1900]
    if res1 != exp1:
        return False, (
            f"Con stock 1000, incremento 150 y 6 meses:\n"
            f"Esperado: {exp1}\n"
            f"Obtenido: {res1}\n"
            f"Verifica que el rango comience en 1 y termine en meses + 1."
        )

    # Caso 2: 500 inicial, 50 incremento, 3 meses -> [550, 600, 650]
    res2 = fn(500, 50, 3)
    exp2 = [550, 600, 650]
    if res2 != exp2:
        return False, f"Fallo con 3 meses. Esperado: {exp2}, obtenido: {res2}."

    return True, (
        "¡Excelente uso del bucle for y acumuladores! La proyección mensual simula "
        "el crecimiento aritmético de demanda del almacén con exactitud matemática."
    )

def validate_m2_boss(code: str, env: dict[str, Any], stdout: str) -> tuple[bool, str]:
    if "while " not in code:
        return False, "Debes utilizar un bucle 'while' controlado por una variable centinela / índice."
    if "continue" not in code:
        return False, "Debes usar la instrucción 'continue' para saltar los paquetes marcados como 'CORRUPT'."
    if "break" not in code:
        return False, "Debes usar la instrucción 'break' para interrumpir el bucle al detectar 'CRITICAL_SHUTDOWN'."

    if "procesar_flujo_almacen" not in env:
        return False, "Falta definir la función 'procesar_flujo_almacen'."

    fn = env["procesar_flujo_almacen"]
    if not callable(fn):
        return False, "'procesar_flujo_almacen' debe ser una función."

    # Caso 1: Flujo mixto con corruptos y shutdown
    test_stream = [
        "PAQUETE_A",
        "CORRUPT",
        "PAQUETE_B",
        "PAQUETE_C",
        "CORRUPT",
        "CRITICAL_SHUTDOWN",
        "PAQUETE_D"  # No debe ser procesado
    ]

    total, validos = fn(test_stream)
    expected_validos = ["PAQUETE_A", "PAQUETE_B", "PAQUETE_C"]

    if validos != expected_validos:
        return False, (
            f"La lista de paquetes procesados no coincide.\n"
            f"Esperado: {expected_validos}\n"
            f"Obtenido: {validos}\n"
            f"Asegúrate de saltar 'CORRUPT' y no procesar elementos después de 'CRITICAL_SHUTDOWN'."
        )

    if total != len(expected_validos):
        return False, f"El contador total debe ser {len(expected_validos)}, pero obtuviste {total}."

    return True, (
        "⚡ ¡JEFE DERROTADO: EL BUCLE INFINITO HA SIDO DESTRUIDO! ⚡\n"
        "Dominaste el bucle while defensivo: incrementaste el centinela antes del continue, "
        "escapaste en el momento crítico con break y evitaste un congelamiento del sistema."
    )

WORLD_02 = World(
    world_id="M2",
    number=2,
    title="Las Puertas Lógicas",
    week_mapped="Semana 02: Estructuras de Control, Lógica Condicional y Bucles",
    lore=(
        "Has activado los núcleos de Nexus-01, pero el Almacén de Carga y Enrutamiento está descontrolado. "
        "Las compuertas neumáticas están trabadas por una directiva booleana inconsistente, y una rutina "
        "saboteadora ha creado un bucle infinito en las cintas transportadoras. Debes forjar la lógica "
        "de acceso, enrutar los despachos y neutralizar la anomalía cíclica."
    ),
    challenges=[
        Challenge(
            challenge_id="M2_CH01",
            title="Misión 2.1: El Filtro de Acceso Biomagnético",
            objective="Construir la función 'verificar_acceso' con lógica booleana y evaluación de cortocircuito.",
            business_analogy=(
                "En ciberseguridad y gobierno de datos, los permisos de acceso requieren reglas combinadas "
                "(roles, tokens temporales y directivas de bloqueo de emergencia)."
            ),
            gotcha_alert="Recuerda que en Python 'and' tiene mayor precedencia que 'or'. Usa paréntesis para agrupar.",
            starter_code=(
                "def verificar_acceso(nivel_seguridad: int, token_valido: bool, sistema_bloqueado: bool, es_superadministrador: bool) -> bool:\n"
                "    \"\"\"\n"
                "    Retorna True si:\n"
                "    - es_superadministrador es True (acceso directo, sin importar bloqueo)\n"
                "    O BIEN:\n"
                "    - nivel_seguridad >= 3 AND token_valido es True AND NOT sistema_bloqueado\n"
                "    De lo contrario, retorna False.\n"
                "    \"\"\"\n"
                "    # Escribe tu lógica booleana aquí:\n"
                "    pass\n"
            ),
            hints=[
                "Usa paréntesis: (nivel_seguridad >= 3 and token_valido and not sistema_bloqueado)",
                "Combina con 'or es_superadministrador'",
                "Puedes retornar directamente la expresión booleana: return (...)"
            ],
            xp_reward=150,
            validation_function=validate_m2_ch01
        ),
        Challenge(
            challenge_id="M2_CH02",
            title="Misión 2.2: El Enrutador de Tarifas",
            objective="Implementar la política comercial de clasificación de tarifas con if/elif/else.",
            business_analogy=(
                "Automatización de reglas de negocio en e-commerce: tarifas dinámicas de envío según "
                "monto de ticket y condición de fidelidad del cliente (VIP)."
            ),
            gotcha_alert="Evalúa primero las condiciones más específicas (como el envío gratis VIP o tickets altos).",
            starter_code=(
                "def calcular_tarifa_envio(monto_compra: float, es_vip: bool) -> tuple[float, str]:\n"
                "    \"\"\"\n"
                "    Reglas:\n"
                "    - Si monto_compra >= 200 o (monto_compra >= 100 y es_vip):\n"
                "        retorna (0.0, 'Envío Gratis Premium')\n"
                "    - Si monto_compra >= 100:\n"
                "        retorna (10.0, 'Tarifa Reducida')\n"
                "    - En cualquier otro caso:\n"
                "        retorna (20.0, 'Tarifa Regular')\n"
                "    \"\"\"\n"
                "    # Implementa tu jerarquía if/elif/else:\n"
                "    pass\n"
            ),
            hints=[
                "if monto_compra >= 200 or (monto_compra >= 100 and es_vip): return (0.0, 'Envío Gratis Premium')",
                "elif monto_compra >= 100: return (10.0, 'Tarifa Reducida')",
                "else: return (20.0, 'Tarifa Regular')"
            ],
            xp_reward=200,
            required_ast_nodes=[ast.If],
            validation_function=validate_m2_ch02
        ),
        Challenge(
            challenge_id="M2_CH03",
            title="Misión 2.3: La Cadena de Proyección",
            objective="Usar un bucle 'for' con range(1, meses + 1) y un acumulador para proyectar stock.",
            business_analogy=(
                "Simulación financiera y proyecciones de demanda de inventario mes a mes sin recurrir a cálculos manuales."
            ),
            gotcha_alert="Recuerda que range(1, meses) excluye el último mes. Debes usar range(1, meses + 1).",
            starter_code=(
                "def proyectar_abastecimiento(stock_inicial: int, incremento_mensual: int, meses: int) -> list[int]:\n"
                "    \"\"\"\n"
                "    Retorna una lista con el stock acumulado al final de cada mes.\n"
                "    Ejemplo: stock 1000, incremento 150, 6 meses -> [1150, 1300, 1450, 1600, 1750, 1900]\n"
                "    \"\"\"\n"
                "    proyeccion = []\n"
                "    stock_actual = stock_inicial\n"
                "    # Escribe el bucle for con range:\n"
                "    \n"
                "    return proyeccion\n"
            ),
            hints=[
                "for mes in range(1, meses + 1):",
                "    stock_actual += incremento_mensual",
                "    proyeccion.append(stock_actual)"
            ],
            xp_reward=200,
            required_ast_nodes=[ast.For],
            validation_function=validate_m2_ch03
        ),
        Challenge(
            challenge_id="M2_BOSS",
            title="BOSS FIGHT 2: El Bucle Infinito del Saboteador",
            objective="Controlar un bucle while defensivo con centinela, continue para datos corruptos y break de emergencia.",
            business_analogy=(
                "Procesamiento por lotes (batch processing) de transmisiones corruptas: tolerar fallas individuales sin "
                "congelar el pipeline analítico y detenerse con seguridad ante señales de terminación."
            ),
            gotcha_alert="¡LA TRAMPA MORTAL!: Si usas 'continue' en un bucle while sin antes incrementar el índice, "
                         "el índice nunca cambiará y caerás en un bucle infinito real.",
            starter_code=(
                "def procesar_flujo_almacen(paquetes: list[str]) -> tuple[int, list[str]]:\n"
                "    \"\"\"\n"
                "    Procesa la lista de paquetes con un bucle while:\n"
                "    - Si el elemento es 'CORRUPT': saltarlo con continue (¡recuerda incrementar el índice antes!).\n"
                "    - Si el elemento es 'CRITICAL_SHUTDOWN': detener el bucle inmediatamente con break.\n"
                "    - Si es válido: agregarlo a la lista de procesados.\n"
                "    Retorna (cantidad_validos, lista_validos).\n"
                "    \"\"\"\n"
                "    i = 0\n"
                "    procesados = []\n"
                "    \n"
                "    while i < len(paquetes):\n"
                "        paquete = paquetes[i]\n"
                "        \n"
                "        # Escribe las cláusulas para 'CRITICAL_SHUTDOWN', 'CORRUPT' y válidos:\n"
                "        pass\n"
                "        \n"
                "    return len(procesados), procesados\n"
            ),
            hints=[
                "if paquete == 'CRITICAL_SHUTDOWN': break",
                "if paquete == 'CORRUPT': i += 1; continue",
                "procesados.append(paquete); i += 1"
            ],
            xp_reward=350,
            is_boss=True,
            required_ast_nodes=[ast.While, ast.Break, ast.Continue],
            validation_function=validate_m2_boss
        )
    ]
)
