"""
Evaluador de código Python para CyberKernel RPG.
Ejecuta código en un sandbox seguro, analiza sintaxis con AST y traduce
errores nativos (Tracebacks) a explicaciones y mecánicas didácticas para el juego.
"""
import ast
import io
import sys
import traceback

class CodeEvaluator:
    # Diccionario de contraataques pedagógicos por excepción
    TRACEBACK_LORE = {
        "SyntaxError": {
            "name": "GLITCH DE SINTAXIS",
            "boss_quote": "¡Ja! Ni siquiera el compilador entiende tus caracteres corruptos. ¿Olvidaste dos puntos ':' o cerrar un paréntesis?",
            "damage": 15
        },
        "TypeError": {
            "name": "COLISIÓN DE TIPOS",
            "boss_quote": "¡Incompatibilidad detected! Intentaste sumar texto con números o llamaste a un entero como si fuera función.",
            "damage": 20
        },
        "IndexError": {
            "name": "DESBORDE DE MATRIZ",
            "boss_quote": "¡Caíste al vacío de la memoria! Intentaste acceder a un índice fuera del tamaño de la lista.",
            "damage": 25
        },
        "KeyError": {
            "name": "LLAVE INEXISTENTE",
            "boss_quote": "Esa clave no existe en mi diccionario hash. ¡Tus peticiones no abren ninguna cerradura!",
            "damage": 20
        },
        "ZeroDivisionError": {
            "name": "SINGULARIDAD CERO",
            "boss_quote": "¡Dividir por cero rasgó el tejido del espacio en memoria! El kernel se tambalea.",
            "damage": 30
        },
        "AttributeError": {
            "name": "MÉTODO FANTASMA",
            "boss_quote": "Ese objeto no posee ese método ni atributo. ¿Diseñaste bien tu clase?",
            "damage": 20
        },
        "NameError": {
            "name": "VARIABLE NO DEFINIDA",
            "boss_quote": "Invocaste un identificador que jamás fue declarado en este ámbito local.",
            "damage": 15
        },
        "RecursionError": {
            "name": "DESBORDAMIENTO DE PILA",
            "boss_quote": "¡Tu función recursiva carece de caso base! La pila de llamadas explotó en pedazos.",
            "damage": 35
        }
    }

    @classmethod
    def analyze_ast(cls, code_str, required_nodes=None, forbidden_nodes=None):
        """Verifica si el código contiene ciertas estructuras sintácticas."""
        try:
            tree = ast.parse(code_str)
        except SyntaxError as e:
            return False, f"SyntaxError en línea {e.lineno}: {e.msg}"

        found_node_types = {type(node).__name__ for node in ast.walk(tree)}

        if required_nodes:
            for req in required_nodes:
                if req not in found_node_types:
                    return False, f"Requisito no cumplido: Debes usar la estructura sintáctica '{req}'."

        if forbidden_nodes:
            for forb in forbidden_nodes:
                if forb in found_node_types:
                    return False, f"Restricción violada: No está permitido usar '{forb}' en este desafío."

        return True, "AST válido"

    @classmethod
    def execute_and_test(cls, user_code, test_cases, required_nodes=None, function_name=None):
        """
        Ejecuta el código del usuario y corre casos de prueba.
        test_cases: lista de tuplas (argumentos, resultado_esperado)
        o lista de asertos.
        """
        # 1. Validar sintaxis y AST
        valid_ast, ast_msg = cls.analyze_ast(user_code, required_nodes)
        if not valid_ast:
            return {
                "success": False,
                "error_type": "SyntaxError",
                "lore": cls.TRACEBACK_LORE.get("SyntaxError"),
                "details": ast_msg,
                "stdout": ""
            }

        # 2. Entorno aislado
        safe_globals = {
            "__builtins__": {
                "range": range,
                "len": len,
                "sum": sum,
                "min": min,
                "max": max,
                "sorted": sorted,
                "reversed": reversed,
                "list": list,
                "dict": dict,
                "set": set,
                "tuple": tuple,
                "str": str,
                "int": int,
                "float": float,
                "bool": bool,
                "print": print,
                "zip": zip,
                "enumerate": enumerate,
                "map": map,
                "filter": filter,
                "abs": abs,
                "round": round,
                "all": all,
                "any": any
            }
        }
        local_scope = {}

        # Redirigir stdout para capturar prints
        stdout_capture = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = stdout_capture

        try:
            # Ejecutar definición del código
            exec(user_code, safe_globals, local_scope)

            # Si se especificó una función a evaluar
            if function_name:
                if function_name not in local_scope or not callable(local_scope[function_name]):
                    sys.stdout = old_stdout
                    return {
                        "success": False,
                        "error_type": "NameError",
                        "lore": cls.TRACEBACK_LORE.get("NameError"),
                        "details": f"No se encontró la función '{function_name}()' definida en tu código.",
                        "stdout": stdout_capture.getvalue()
                    }

                func = local_scope[function_name]
                for idx, (args, expected) in enumerate(test_cases, 1):
                    # Proteger llamadas contra argumentos múltiples o individuales
                    if isinstance(args, tuple):
                        result = func(*args)
                    else:
                        result = func(args)

                    if result != expected:
                        sys.stdout = old_stdout
                        return {
                            "success": False,
                            "error_type": "AssertionError",
                            "lore": {
                                "name": "ERROR DE ASERCIÓN LÓGICA",
                                "boss_quote": f"¡Tu resultado no coincide con la especificación! En la prueba {idx} con entrada {args}, entregaste '{result}', pero esperaba '{expected}'.",
                                "damage": 18
                            },
                            "details": f"Test #{idx} falló: {func.__name__}({args}) -> {result} != {expected}",
                            "stdout": stdout_capture.getvalue()
                        }
            else:
                # Si es un script de salida o evaluación por variables
                for var_name, expected_val in test_cases:
                    if var_name not in local_scope:
                        sys.stdout = old_stdout
                        return {
                            "success": False,
                            "error_type": "NameError",
                            "lore": cls.TRACEBACK_LORE.get("NameError"),
                            "details": f"La variable requerida '{var_name}' no existe en tu entorno final.",
                            "stdout": stdout_capture.getvalue()
                        }
                    actual = local_scope[var_name]
                    if actual != expected_val:
                        sys.stdout = old_stdout
                        return {
                            "success": False,
                            "error_type": "AssertionError",
                            "lore": {
                                "name": "VALOR INCORRECTO EN MEMORIA",
                                "boss_quote": f"La variable '{var_name}' contiene '{actual}', pero el protocolo exige '{expected_val}'.",
                                "damage": 15
                            },
                            "details": f"{var_name} = {actual} (se esperaba {expected_val})",
                            "stdout": stdout_capture.getvalue()
                        }

            sys.stdout = old_stdout
            return {
                "success": True,
                "error_type": None,
                "lore": None,
                "details": "¡Código validado exitosamente! Protocolo ejecutado sin excepciones.",
                "stdout": stdout_capture.getvalue()
            }

        except Exception as e:
            sys.stdout = old_stdout
            err_name = type(e).__name__
            lore = cls.TRACEBACK_LORE.get(err_name, {
                "name": f"ERROR INESPERADO: {err_name}",
                "boss_quote": f"Tu código detonó un error imprevisto: {str(e)}",
                "damage": 20
            })
            return {
                "success": False,
                "error_type": err_name,
                "lore": lore,
                "details": f"{err_name}: {str(e)}",
                "stdout": stdout_capture.getvalue()
            }
