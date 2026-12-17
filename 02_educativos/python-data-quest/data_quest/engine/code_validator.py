import ast
import io
import sys
import traceback
from typing import Any
from data_quest.engine.models import Challenge, ValidationResult

class CodeValidator:
    """Motor de análisis estático, ejecución en sandbox y feedback pedagógico."""

    @classmethod
    def evaluate(cls, challenge: Challenge, user_code: str) -> ValidationResult:
        user_code = user_code.strip()
        if not user_code:
            return ValidationResult(
                success=False,
                feedback="⚠️ El editor está vacío. Escribe tu código Python antes de ejecutar.",
                error_message="Código vacío."
            )

        # 1. Validación de Sintaxis (AST Parse)
        try:
            tree = ast.parse(user_code)
        except SyntaxError as e:
            err_details = f"Línea {e.lineno}: {e.msg}"
            return ValidationResult(
                success=False,
                feedback=f"❌ Error de Sintaxis (SyntaxError): {err_details}\nRevisa que los paréntesis, comillas y dos puntos ':' estén bien cerrados.",
                error_message=str(e)
            )

        # 2. Inspección Estática de Nodos AST Obligatorios
        if challenge.required_ast_nodes:
            all_node_types = {type(node) for node in ast.walk(tree)}
            missing = [req for req in challenge.required_ast_nodes if req not in all_node_types]
            if missing:
                node_names = ", ".join([req.__name__ for req in missing])
                return ValidationResult(
                    success=False,
                    feedback=f"⚠️ Estructura pedagógica no detectada. El reto requiere usar: [{node_names}].\n"
                             f"Asegúrate de implementar la estructura de control o tipo solicitada.",
                    error_message=f"Falta nodo AST: {node_names}"
                )

        # 3. Inspección de Nodos Prohibidos
        if challenge.forbidden_ast_nodes:
            all_node_types = {type(node) for node in ast.walk(tree)}
            forbidden = [forb for forb in challenge.forbidden_ast_nodes if forb in all_node_types]
            if forbidden:
                node_names = ", ".join([forb.__name__ for forb in forbidden])
                return ValidationResult(
                    success=False,
                    feedback=f"⛔ Práctica no permitida en este desafío: uso de [{node_names}].",
                    error_message=f"Nodo AST prohibido: {node_names}"
                )

        # 4. Ejecución en Sandbox con Captura de Salida
        captured_stdout = io.StringIO()
        old_stdout = sys.stdout

        # Entorno seguro con builtins estándar
        sandbox_globals: dict[str, Any] = {
            "__builtins__": __builtins__,
        }

        try:
            sys.stdout = captured_stdout
            exec(user_code, sandbox_globals)
        except ZeroDivisionError as e:
            return ValidationResult(
                success=False,
                feedback="💥 ZeroDivisionError: Intentaste dividir entre cero. Verifica las fórmulas matemáticas.",
                error_message=str(e),
                gotcha_triggered="División por cero"
            )
        except TypeError as e:
            gotcha = None
            msg = str(e)
            if "can only concatenate str" in msg or "unsupported operand type" in msg:
                gotcha = "Trampa Común: Intentaste operar tipos incompatibles (ej. concatenar str con int/float sin casting)."
            return ValidationResult(
                success=False,
                feedback=f"💥 TypeError: {msg}\n{gotcha or 'Verifica los tipos de datos de las variables operadas.'}",
                error_message=msg,
                gotcha_triggered=gotcha
            )
        except NameError as e:
            return ValidationResult(
                success=False,
                feedback=f"💥 NameError: {e}\nAsegúrate de haber definido y escrito exactamente los nombres de variables solicitados.",
                error_message=str(e)
            )
        except Exception as e:
            tb = traceback.format_exc(limit=2)
            return ValidationResult(
                success=False,
                feedback=f"💥 Error durante la ejecución ({type(e).__name__}): {e}\n{tb}",
                error_message=str(e)
            )
        finally:
            sys.stdout = old_stdout

        output_text = captured_stdout.getvalue()

        # 5. Evaluación de Reglas del Reto
        try:
            is_valid, pedagogical_feedback = challenge.validation_function(
                user_code, sandbox_globals, output_text
            )
        except AssertionError as ae:
            return ValidationResult(
                success=False,
                feedback=f"❌ Falló una prueba de validación:\n{ae}",
                stdout_output=output_text,
                error_message=str(ae)
            )
        except Exception as ex:
            return ValidationResult(
                success=False,
                feedback=f"❌ Error al comprobar la solución: {ex}",
                stdout_output=output_text,
                error_message=str(ex)
            )

        if is_valid:
            return ValidationResult(
                success=True,
                feedback=f"🎉 ¡RETO SUPERADO CON ÉXITO!\n{pedagogical_feedback}",
                stdout_output=output_text,
                xp_earned=challenge.xp_reward
            )
        else:
            return ValidationResult(
                success=False,
                feedback=f"🔍 Casi lo logras, pero falta un ajuste:\n{pedagogical_feedback}",
                stdout_output=output_text
            )
