"""
Banco de Desafíos de CyberKernel RPG.
Organizado progresivamente en 5 Sectores académicos de Fundamentos de Programación.
"""

CHALLENGES = {
    # =========================================================================
    # SECTOR 0: The Bootloader (Variables, Tipos, Aritmética y Condicionales)
    # =========================================================================
    "sec0_ch1": {
        "id": "sec0_ch1",
        "sector": 0,
        "title": "Despertar del Kernel: Tipos y Variables",
        "enemy": "Sentinel-Byte",
        "description": "Calcula el consumo de memoria total. Asigna a 'consumo_total' la suma de 'ram_base' (int 1024) y 'ram_extra' (int 512), y a 'alerta' un bool (True si consumo_total > 1500, False de lo contrario).",
        "starter_code": "# Declara las variables solicitadas:\nram_base = 1024\nram_extra = 512\nconsumo_total = ram_base + ram_extra\nalerta = consumo_total > 1500\n",
        "test_type": "variables",
        "tests": [("consumo_total", 1536), ("alerta", True)],
        "required_nodes": None,
        "hint": "Usa operadores aritméticos '+' y de comparación '>'."
    },
    "sec0_ch2": {
        "id": "sec0_ch2",
        "sector": 0,
        "title": "Firewall de Acceso: Condicionales if/elif/else",
        "enemy": "Gatekeeper-Bit",
        "description": "Crea una función 'verificar_acceso(credencial, nivel)' que retorne:\n- 'ROOT' si credencial == 'admin' y nivel >= 5\n- 'USER' si credencial == 'user' o nivel >= 1\n- 'DENIED' en cualquier otro caso.",
        "starter_code": "def verificar_acceso(credencial, nivel):\n    # Escribe tu lógica de condicionales aquí\n    if credencial == 'admin' and nivel >= 5:\n        return 'ROOT'\n    elif credencial == 'user' or nivel >= 1:\n        return 'USER'\n    else:\n        return 'DENIED'\n",
        "test_type": "function",
        "func_name": "verificar_acceso",
        "tests": [
            (("admin", 5), "ROOT"),
            (("admin", 3), "USER"),
            (("user", 0), "USER"),
            (("guest", 0), "DENIED")
        ],
        "required_nodes": ["If"],
        "hint": "Utiliza if, elif, else con los operadores lógicos 'and' y 'or'."
    },

    # =========================================================================
    # SECTOR 1: The Loop Firewall (Bucles for / while, range, acumuladores)
    # =========================================================================
    "sec1_ch1": {
        "id": "sec1_ch1",
        "sector": 1,
        "title": "Purga de Paquetes: Bucle for & Acumuladores",
        "enemy": "Chronos-Daemon",
        "description": "Define la función 'sumar_pares(numeros)' que reciba una lista de enteros y retorne la suma únicamente de los números pares.",
        "starter_code": "def sumar_pares(numeros):\n    total = 0\n    for n in numeros:\n        if n % 2 == 0:\n            total += n\n    return total\n",
        "test_type": "function",
        "func_name": "sumar_pares",
        "tests": [
            ([1, 2, 3, 4, 5, 6], 12),
            ([7, 9, 11], 0),
            ([2, 4, 8], 14)
        ],
        "required_nodes": ["For"],
        "hint": "Itera con 'for n in numeros:' y verifica si 'n % 2 == 0'."
    },
    "sec1_ch2": {
        "id": "sec1_ch2",
        "sector": 1,
        "title": "Drenaje de Batería: Bucle while & Flags",
        "enemy": "Glitch-Spike",
        "description": "Crea una función 'contar_pasos_drenaje(energia, consumo_por_paso)' que use un bucle while para contar cuántos ciclos completos puede ejecutarse antes de que la energía sea menor al consumo.",
        "starter_code": "def contar_pasos_drenaje(energia, consumo_por_paso):\n    pasos = 0\n    while energia >= consumo_por_paso:\n        energia -= consumo_por_paso\n        pasos += 1\n    return pasos\n",
        "test_type": "function",
        "func_name": "contar_pasos_drenaje",
        "tests": [
            ((100, 25), 4),
            ((50, 15), 3),
            ((10, 20), 0)
        ],
        "required_nodes": ["While"],
        "hint": "Mantén la condición 'while energia >= consumo_por_paso:' y descuenta en cada vuelta."
    },

    # =========================================================================
    # SECTOR 2: The Memory Grid (Listas, Diccionarios, Sets, Tuplas y Comprehensions)
    # =========================================================================
    "sec2_ch1": {
        "id": "sec2_ch1",
        "sector": 2,
        "title": "Indexación y Slicing: Hydra Array",
        "enemy": "Hydra-Index",
        "description": "Crea una función 'extraer_segmento(datos)' que reciba una lista de al menos 5 elementos y retorne una nueva lista que contenga los elementos desde el índice 1 hasta el 3 (inclusivo) en orden inverso.",
        "starter_code": "def extraer_segmento(datos):\n    # datos[1:4] toma índices 1, 2 y 3. Luego [::-1] invierte.\n    sub = datos[1:4]\n    return sub[::-1]\n",
        "test_type": "function",
        "func_name": "extraer_segmento",
        "tests": [
            ([10, 20, 30, 40, 50], [40, 30, 20]),
            (["a", "b", "c", "d", "e", "f"], ["d", "c", "b"])
        ],
        "required_nodes": None,
        "hint": "Usa slicing con índices positivos y paso negativo: datos[1:4][::-1] o datos[3:0:-1]."
    },
    "sec2_ch2": {
        "id": "sec2_ch2",
        "sector": 2,
        "title": "Hash Table: Conteo de Frecuencias con Diccionarios",
        "enemy": "Key-Specter",
        "description": "Define la función 'inventario_frecuencias(items)' que tome una lista de strings y devuelva un diccionario con la cantidad de apariciones de cada elemento.",
        "starter_code": "def inventario_frecuencias(items):\n    conteo = {}\n    for item in items:\n        conteo[item] = conteo.get(item, 0) + 1\n    return conteo\n",
        "test_type": "function",
        "func_name": "inventario_frecuencias",
        "tests": [
            (["bug", "patch", "bug", "virus"], {"bug": 2, "patch": 1, "virus": 1}),
            (["cpu", "cpu", "cpu"], {"cpu": 3})
        ],
        "required_nodes": ["Dict"],
        "hint": "Usa conteo[item] = conteo.get(item, 0) + 1 o verifica con 'if item in conteo'."
    },
    "sec2_ch3": {
        "id": "sec2_ch3",
        "sector": 2,
        "title": "Filtrado Rápido: List Comprehensions",
        "enemy": "Comprehension-Wraith",
        "description": "Define 'filtrar_cuadrados_impares(numeros)' que use una sola línea de comprensión de listas para retornar el cuadrado de los números impares.",
        "starter_code": "def filtrar_cuadrados_impares(numeros):\n    return [n ** 2 for n in numeros if n % 2 != 0]\n",
        "test_type": "function",
        "func_name": "filtrar_cuadrados_impares",
        "tests": [
            ([1, 2, 3, 4, 5], [1, 9, 25]),
            ([2, 4, 6], [])
        ],
        "required_nodes": ["ListComp"],
        "hint": "[n**2 for n in numeros if n % 2 != 0]"
    },

    # =========================================================================
    # SECTOR 3: The Object Foundry (Clases, Atributos, Métodos y Herencia)
    # =========================================================================
    "sec3_ch1": {
        "id": "sec3_ch1",
        "sector": 3,
        "title": "Instanciación de Clases: El Constructor __init__",
        "enemy": "Lord Polymorph",
        "description": "Define la clase 'BotHacker' con un constructor __init__(self, nombre, ram) que inicialice los atributos de instancia self.nombre y self.ram. Agrega el método 'consumir_ram(self, cantidad)' que reste esa cantidad a self.ram y retorne la ram restante.",
        "starter_code": "class BotHacker:\n    def __init__(self, nombre, ram):\n        self.nombre = nombre\n        self.ram = ram\n    \n    def consumir_ram(self, cantidad):\n        self.ram -= cantidad\n        return self.ram\n",
        "test_type": "class_test",
        "class_name": "BotHacker",
        "tests": [
            # Evaluador especial para clases
        ],
        "required_nodes": ["ClassDef"],
        "hint": "Declara class BotHacker:, luego def __init__(self, nombre, ram): self.nombre = nombre; self.ram = ram."
    },

    # =========================================================================
    # SECTOR 4: The Kernel Core (Manejo de Excepciones, Recursión y Algoritmia)
    # =========================================================================
    "sec4_ch1": {
        "id": "sec4_ch1",
        "sector": 4,
        "title": "Blindaje de Excepciones: try / except",
        "enemy": "Singularity-Root",
        "description": "Crea una función 'division_segura(numerador, denominador)' que divida los dos números. Si ocurre un ZeroDivisionError, captura la excepción y retorna el string 'INF'. Si ocurre un TypeError, retorna 'INVALID'. Si todo sale bien, retorna el resultado de la división.",
        "starter_code": "def division_segura(numerador, denominador):\n    try:\n        return numerador / denominador\n    except ZeroDivisionError:\n        return 'INF'\n    except TypeError:\n        return 'INVALID'\n",
        "test_type": "function",
        "func_name": "division_segura",
        "tests": [
            ((10, 2), 5.0),
            ((8, 0), "INF"),
            (("8", 2), "INVALID")
        ],
        "required_nodes": ["Try"],
        "hint": "Usa try: ... except ZeroDivisionError: return 'INF' except TypeError: return 'INVALID'."
    },
    "sec4_ch2": {
        "id": "sec4_ch2",
        "sector": 4,
        "title": "Invocación Fractal: Recursión con Caso Base",
        "enemy": "Omega-Kernel",
        "description": "Crea la función 'factorial(n)' recursiva. Debe tener un caso base: si n <= 1 retornar 1. De lo contrario, retornar n * factorial(n - 1).",
        "starter_code": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n",
        "test_type": "function",
        "func_name": "factorial",
        "tests": [
            (0, 1),
            (1, 1),
            (5, 120),
            (6, 720)
        ],
        "required_nodes": ["If"],
        "hint": "La recursión necesita una condición de parada para no provocar RecursionError."
    }
}
