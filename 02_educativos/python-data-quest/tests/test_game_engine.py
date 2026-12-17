import unittest
import sys
from pathlib import Path

root_dir = Path(__file__).resolve().parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

from data_quest.engine.code_validator import CodeValidator
from data_quest.engine.models import PlayerProfile
from data_quest.worlds.registry import WorldRegistry

class TestGameEngine(unittest.TestCase):

    def setUp(self):
        self.world_1 = WorldRegistry.get_world(1)
        self.world_2 = WorldRegistry.get_world(2)

    def test_m1_ch01_success(self):
        ch = self.world_1.challenges[0]
        code = (
            "servidor_nombre = 'Nexus-01'\n"
            "nucleos_activos = 8\n"
            "frecuencia_ghz = 3.65\n"
            "en_linea = True\n"
            "sistema_operativo = 'Ubuntu Linux 22.04'\n"
        )
        res = CodeValidator.evaluate(ch, code)
        self.assertTrue(res.success, f"Fallo inesperado: {res.feedback}")
        self.assertEqual(res.xp_earned, 100)

    def test_m1_ch01_type_failure(self):
        ch = self.world_1.challenges[0]
        code = (
            "servidor_nombre = 'Nexus-01'\n"
            "nucleos_activos = '8'\n"  # String en vez de int
            "frecuencia_ghz = 3.65\n"
            "en_linea = True\n"
            "sistema_operativo = 'Ubuntu Linux 22.04'\n"
        )
        res = CodeValidator.evaluate(ch, code)
        self.assertFalse(res.success)
        self.assertIn("debe ser de tipo 'int'", res.feedback)

    def test_m1_ch02_arithmetic_success(self):
        ch = self.world_1.challenges[1]
        code = (
            "sensor_a_raw = '450'\n"
            "sensor_b_raw = '12.75'\n"
            "sensor_a = int(sensor_a_raw)\n"
            "sensor_b = float(sensor_b_raw)\n"
            "energia_total = sensor_a + sensor_b\n"
            "carga_por_condensador = sensor_a // 3\n"
            "energia_residual = sensor_a % 3\n"
        )
        res = CodeValidator.evaluate(ch, code)
        self.assertTrue(res.success, f"Fallo inesperado: {res.feedback}")
        self.assertEqual(res.xp_earned, 150)

    def test_m1_ch03_fstring_success(self):
        ch = self.world_1.challenges[2]
        code = (
            "costo_por_kwh = 15.50\n"
            "consumo_mensual = 1250\n"
            "costo_total = costo_por_kwh * consumo_mensual\n"
            "reporte_financiero = f'Costo Proyectado: S/. {costo_total:,.2f}'\n"
        )
        res = CodeValidator.evaluate(ch, code)
        self.assertTrue(res.success, f"Fallo inesperado: {res.feedback}")

    def test_m1_boss_success(self):
        boss = self.world_1.challenges[3]
        code = (
            "potencia_mw = 14\n"
            "factor_tiempo = 3.5\n"
            "resistencia_termica = 7.0\n"
            "calor_disipado = ((potencia_mw ** 2) * factor_tiempo) / (resistencia_termica + 5.0)\n"
            "alerta_critica = calor_disipado > 50.0\n"
            "calor_redondeado = round(calor_disipado, 2)\n"
        )
        res = CodeValidator.evaluate(boss, code)
        self.assertTrue(res.success, f"Fallo inesperado: {res.feedback}")
        self.assertEqual(res.xp_earned, 300)

    def test_m2_ch01_boolean_logic(self):
        ch = self.world_2.challenges[0]
        code = (
            "def verificar_acceso(nivel_seguridad: int, token_valido: bool, sistema_bloqueado: bool, es_superadministrador: bool) -> bool:\n"
            "    return es_superadministrador or (nivel_seguridad >= 3 and token_valido and not sistema_bloqueado)\n"
        )
        res = CodeValidator.evaluate(ch, code)
        self.assertTrue(res.success, f"Fallo inesperado: {res.feedback}")

    def test_m2_ch02_if_elif_else(self):
        ch = self.world_2.challenges[1]
        code = (
            "def calcular_tarifa_envio(monto_compra: float, es_vip: bool) -> tuple[float, str]:\n"
            "    if monto_compra >= 200 or (monto_compra >= 100 and es_vip):\n"
            "        return (0.0, 'Envío Gratis Premium')\n"
            "    elif monto_compra >= 100:\n"
            "        return (10.0, 'Tarifa Reducida')\n"
            "    else:\n"
            "        return (20.0, 'Tarifa Regular')\n"
        )
        res = CodeValidator.evaluate(ch, code)
        self.assertTrue(res.success, f"Fallo inesperado: {res.feedback}")

    def test_m2_ch03_for_loop(self):
        ch = self.world_2.challenges[2]
        code = (
            "def proyectar_abastecimiento(stock_inicial: int, incremento_mensual: int, meses: int) -> list[int]:\n"
            "    proyeccion = []\n"
            "    stock_actual = stock_inicial\n"
            "    for mes in range(1, meses + 1):\n"
            "        stock_actual += incremento_mensual\n"
            "        proyeccion.append(stock_actual)\n"
            "    return proyeccion\n"
        )
        res = CodeValidator.evaluate(ch, code)
        self.assertTrue(res.success, f"Fallo inesperado: {res.feedback}")

    def test_m2_boss_while_loop(self):
        boss = self.world_2.challenges[3]
        code = (
            "def procesar_flujo_almacen(paquetes: list[str]) -> tuple[int, list[str]]:\n"
            "    i = 0\n"
            "    procesados = []\n"
            "    while i < len(paquetes):\n"
            "        paquete = paquetes[i]\n"
            "        if paquete == 'CRITICAL_SHUTDOWN':\n"
            "            break\n"
            "        if paquete == 'CORRUPT':\n"
            "            i += 1\n"
            "            continue\n"
            "        procesados.append(paquete)\n"
            "        i += 1\n"
            "    return len(procesados), procesados\n"
        )
        res = CodeValidator.evaluate(boss, code)
        self.assertTrue(res.success, f"Fallo inesperado: {res.feedback}")
        self.assertEqual(res.xp_earned, 350)

    def test_m2_boss_missing_ast_nodes(self):
        boss = self.world_2.challenges[3]
        # Falta While y Continue
        bad_code = (
            "def procesar_flujo_almacen(paquetes):\n"
            "    return len(paquetes), paquetes\n"
        )
        res = CodeValidator.evaluate(boss, bad_code)
        self.assertFalse(res.success)
        self.assertIn("Estructura pedagógica no detectada", res.feedback)

if __name__ == "__main__":
    unittest.main()
