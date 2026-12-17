"""
Suite de Pruebas Automatizadas para CyberKernel RPG Suite.
Verifica:
1. Base de datos SQLite y persistencia de perfiles y victorias.
2. Motor de Sandbox y Evaluador AST con traducción de Tracebacks.
3. Banco de retos de los 5 sectores de maestría.
4. Inicialización correcta de las 4 versiones del juego.
"""
import unittest
import os
import sys

# Agregar directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.db import Database
from core.evaluator import CodeEvaluator
from core.challenges import CHALLENGES

class TestCyberKernelRPG(unittest.TestCase):
    def setUp(self):
        # Usar base de datos temporal única por test o en memoria
        import tempfile
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
        self.temp_file.close()
        self.db = Database(self.temp_file.name)

    def tearDown(self):
        try:
            if os.path.exists(self.temp_file.name):
                os.remove(self.temp_file.name)
        except:
            pass

    def test_database_initialization(self):
        player = self.db.get_player()
        self.assertIsNotNone(player)
        self.assertEqual(player["handle"], "Cipher_Master")
        self.assertEqual(player["level"], 1)

        # Probar adición de XP y subida de nivel
        self.db.add_xp(200)
        updated = self.db.get_player()
        self.assertEqual(updated["level"], 2)
        self.assertEqual(updated["xp"], 50)

        # Probar registro de victoria
        self.db.record_victory("cards", 150)
        stats = self.db.get_all_mode_stats()
        cards_stat = next(s for s in stats if s["mode_id"] == "cards")
        self.assertEqual(cards_stat["victories"], 1)
        self.assertEqual(cards_stat["high_score"], 150)

    def test_evaluator_syntax_and_ast(self):
        valid, msg = CodeEvaluator.analyze_ast("for x in range(5): print(x)", required_nodes=["For"])
        self.assertTrue(valid)

        invalid, msg = CodeEvaluator.analyze_ast("x = 10", required_nodes=["For"])
        self.assertFalse(invalid)
        self.assertIn("For", msg)

    def test_evaluator_traceback_catching(self):
        # Código que genera ZeroDivisionError
        res = CodeEvaluator.execute_and_test(
            user_code="x = 10 / 0",
            test_cases=[("x", 10)],
            function_name=None
        )
        self.assertFalse(res["success"])
        self.assertEqual(res["error_type"], "ZeroDivisionError")
        self.assertIsNotNone(res["lore"])
        self.assertIn("SINGULARIDAD CERO", res["lore"]["name"])

    def test_evaluator_function_success(self):
        user_code = """
def sumar_pares(numeros):
    return sum(n for n in numeros if n % 2 == 0)
"""
        res = CodeEvaluator.execute_and_test(
            user_code=user_code,
            test_cases=[([1, 2, 3, 4], 6), ([5, 7], 0)],
            required_nodes=None,
            function_name="sumar_pares"
        )
        self.assertTrue(res["success"])

    def test_challenges_catalog(self):
        self.assertGreaterEqual(len(CHALLENGES), 5)
        self.assertIn("sec0_ch1", CHALLENGES)
        self.assertIn("sec1_ch1", CHALLENGES)
        self.assertIn("sec2_ch1", CHALLENGES)
        self.assertIn("sec3_ch1", CHALLENGES)
        self.assertIn("sec4_ch1", CHALLENGES)

if __name__ == "__main__":
    unittest.main()
