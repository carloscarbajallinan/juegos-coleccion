"""
CYBERKERNEL: PROTOCOLO PYTHON - LANZADOR MAESTRO ARCADE (VERSIÓN ALTA LEGIBILIDAD)
Punto de entrada principal para ejecutar cualquiera de las 4 versiones del juego:
1. PyDeck: The Code Deckbuilder (Cartas de Python & Combos)
2. PyCombat: Duelos Tácticos de Código & Tracebacks (Live Python Console)
3. CyberInfiltration: Terminal Hacker & Red de Nodos (Simulador SSH & Red)
4. AlgoDungeon: Laberinto de Bugs & Algoritmos (Dungeon Crawler 2D)
"""
import pygame
import sys
import os

from core.db import Database
from core.ui_theme import (
    DARK_BG, PANEL_BG, PANEL_BORDER, CYAN, MAGENTA, NEON_GREEN, NEON_YELLOW,
    NEON_ORANGE, TEXT_WHITE, TEXT_MUTED, RED_ALERT, BLUE_SHIELD,
    get_fonts, draw_cyber_grid, draw_panel, draw_button
)

from version_cards import PyDeckGame
from version_battles import PyCombatGame
from version_hacker import CyberHackerGame
from version_dungeon import AlgoDungeonGame

def wrap_text(text, font, max_width):
    """Divide un texto en múltiples líneas según el ancho máximo en píxeles."""
    words = text.split(" ")
    lines = []
    current_line = []
    for word in words:
        test_line = " ".join(current_line + [word])
        if font.size(test_line)[0] <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]
    if current_line:
        lines.append(" ".join(current_line))
    return lines

class CyberKernelLauncher:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("CyberKernel: Protocolo Python [Master Arcade Suite]")
        self.screen_width = 1000
        self.screen_height = 680
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        self.clock = pygame.time.Clock()
        self.title_font, self.main_font, self.code_font, self.small_font = get_fonts()
        self.db = Database()

        # Opciones de los 4 Juegos en paralelo
        self.game_cards = [
            {
                "id": "cards",
                "title": "1. PYDECK: CODE DECKBUILDER",
                "subtitle": "Dinámica: Mazo de Cartas & Combos de Código",
                "desc": "Construye tu mazo con funciones y estructuras de Python (for, list comprehension, try/except). Gasta ciclos de CPU para encadenar combos y neutralizar Daemons.",
                "color": MAGENTA,
                "class": PyDeckGame
            },
            {
                "id": "battles",
                "title": "2. PYCOMBAT: DUELOS & TRACEBACKS",
                "subtitle": "Dinámica: RPG por Turnos con Terminal en Vivo",
                "desc": "Escribe y ejecuta código real de Python dentro del juego para atacar a los Bosses. Si tu código falla, sufres el contraataque didáctico de su Traceback.",
                "color": RED_ALERT,
                "class": PyCombatGame
            },
            {
                "id": "hacker",
                "title": "3. CYBERINFILTRATION: HACKER NET",
                "subtitle": "Dinámica: Consola SSH y Red de Servidores",
                "desc": "Navega por la topología de la red mediante comandos (scan, cat, inject). Audita puertos e inyecta exploits de Python para desbloquear accesos hasta Root.",
                "color": NEON_GREEN,
                "class": CyberHackerGame
            },
            {
                "id": "dungeon",
                "title": "4. ALGODUNGEON: LABERINTO BUGS",
                "subtitle": "Dinámica: Explorador 2D & Puzzles Contrarreloj",
                "desc": "Muévete con WASD por la mazmorra de circuitos. Recoge fragmentos de datos y abre compuertas lógicas resolviendo acertijos algorítmicos contra el reloj.",
                "color": NEON_YELLOW,
                "class": AlgoDungeonGame
            }
        ]

    def render(self):
        draw_cyber_grid(self.screen, pygame.time.get_ticks())

        # 1. Título y Cabecera Cyberpunk
        draw_panel(self.screen, (24, 16, 952, 80), border_color=CYAN, bg_color=PANEL_BG)
        t_txt = self.title_font.render("CYBERKERNEL // PROTOCOLO PYTHON", True, CYAN)
        self.screen.blit(t_txt, (42, 24))
        sub_txt = self.main_font.render("Suite de 4 Videojuegos RPG en Paralelo para Dominar Fundamentos de Programación", True, TEXT_WHITE)
        self.screen.blit(sub_txt, (42, 58))

        # 2. Perfil y Estadísticas Globales (desde SQLite)
        player = self.db.get_player()
        draw_panel(self.screen, (24, 106, 952, 52), border_color=NEON_GREEN, bg_color=(16, 22, 42))
        profile_str = f"HACKER: {player['handle']}   |   RANGO: {player['rank']}   |   NIVEL: {player['level']}   |   XP: {player['xp']}   |   DB: SQLite"
        p_txt = self.main_font.render(profile_str, True, NEON_GREEN)
        self.screen.blit(p_txt, (42, 120))

        # 3. Grid 2x2 con los 4 Juegos Disponibles
        mouse_pos = pygame.mouse.get_pos()
        card_w = 464
        card_h = 230
        positions = [
            (24, 172),  # Juego 1: Cartas
            (512, 172), # Juego 2: Duelos
            (24, 420),  # Juego 3: Infiltración
            (512, 420)  # Juego 4: Mazmorra
        ]

        for i, g in enumerate(self.game_cards):
            gx, gy = positions[i]
            r = pygame.Rect(gx, gy, card_w, card_h)
            is_hover = r.collidepoint(mouse_pos)

            # Fondo y bordes
            bg_c = (28, 36, 68) if is_hover else PANEL_BG
            draw_panel(self.screen, r, border_color=g["color"], bg_color=bg_c, border_width=2 if not is_hover else 3)

            # Título del Juego
            title_s = self.main_font.render(g["title"], True, g["color"])
            self.screen.blit(title_s, (gx + 18, gy + 14))

            # Subtítulo de mecánica
            sub_s = self.small_font.render(g["subtitle"], True, TEXT_MUTED)
            self.screen.blit(sub_s, (gx + 18, gy + 38))

            # Descripción ajustada con salto de línea limpio
            lines = wrap_text(g["desc"], self.small_font, card_w - 36)
            for l_idx, line in enumerate(lines[:4]):
                self.screen.blit(self.small_font.render(line, True, TEXT_WHITE), (gx + 18, gy + 66 + l_idx * 20))

            # Estadísticas de ese modo desde la BD
            stats = next((s for s in self.db.get_all_mode_stats() if s["mode_id"] == g["id"]), None)
            if stats:
                st_txt = self.small_font.render(f"Victorias: {stats['victories']}   |   High Score: {stats['high_score']} pts", True, NEON_YELLOW)
                self.screen.blit(st_txt, (gx + 18, gy + 148))

            # Botón JUGAR
            btn_r = pygame.Rect(gx + 18, gy + 175, card_w - 36, 40)
            btn_hover = btn_r.collidepoint(mouse_pos)
            draw_button(self.screen, btn_r, "INICIAR ESTA VERSIÓN", self.main_font, is_hovered=btn_hover, base_color=g["color"])

        pygame.display.flip()

    def launch_game(self, game_cls):
        instance = game_cls(self.screen)
        instance.run()

    def run(self):
        running = True
        positions = [(24, 172), (512, 172), (24, 420), (512, 420)]
        while running:
            self.clock.tick(60)
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_1:
                        self.launch_game(self.game_cards[0]["class"])
                    elif event.key == pygame.K_2:
                        self.launch_game(self.game_cards[1]["class"])
                    elif event.key == pygame.K_3:
                        self.launch_game(self.game_cards[2]["class"])
                    elif event.key == pygame.K_4:
                        self.launch_game(self.game_cards[3]["class"])

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for i, (gx, gy) in enumerate(positions):
                        r = pygame.Rect(gx, gy, 464, 230)
                        if r.collidepoint(mouse_pos):
                            self.launch_game(self.game_cards[i]["class"])
                            break

            self.render()

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    launcher = CyberKernelLauncher()
    launcher.run()
