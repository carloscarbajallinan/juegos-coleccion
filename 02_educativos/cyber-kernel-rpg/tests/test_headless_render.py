"""
Verificación Headless de Inicialización de las 4 versiones y el Lanzador.
"""
import unittest
import os
import sys

os.environ["SDL_VIDEODRIVER"] = "dummy"

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pygame
pygame.init()

from version_cards import PyDeckGame
from version_battles import PyCombatGame
from version_hacker import CyberHackerGame
from version_dungeon import AlgoDungeonGame
from main import CyberKernelLauncher

class TestHeadlessExecution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dummy_screen = pygame.display.set_mode((960, 640))

    def test_version_cards_init_and_render(self):
        g = PyDeckGame(self.dummy_screen)
        self.assertEqual(g.ram, 100)
        self.assertEqual(g.cpu, 3)
        self.assertGreater(len(g.hand), 0)
        g.render()

    def test_version_battles_init_and_render(self):
        g = PyCombatGame(self.dummy_screen)
        self.assertEqual(g.ram, 100)
        self.assertEqual(g.boss_hp, 100)
        self.assertIsNotNone(g.challenge)
        g.render()

    def test_version_hacker_init_and_render(self):
        g = CyberHackerGame(self.dummy_screen)
        self.assertEqual(g.current_node_id, "NODE_1")
        self.assertIn("NODE_1", g.nodes)
        g.process_command("help")
        g.process_command("scan")
        g.render()

    def test_version_dungeon_init_and_render(self):
        g = AlgoDungeonGame(self.dummy_screen)
        self.assertEqual((g.player_x, g.player_y), (1, 1))
        g.move_player(1, 0)
        self.assertEqual((g.player_x, g.player_y), (2, 1))
        g.render()

    def test_main_launcher_render(self):
        launcher = CyberKernelLauncher()
        self.assertEqual(len(launcher.game_cards), 4)
        launcher.render()

if __name__ == "__main__":
    unittest.main()
