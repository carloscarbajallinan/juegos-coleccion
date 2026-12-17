"""
VERSIÓN 4: AlgoDungeon - Laberinto de Bugs & Algoritmos (ALTA LEGIBILIDAD)
Explorador 2D de circuitos digitales con movimiento WASD y acertijos algorítmicos.
Modal de puzzle espacioso, tipografía nítida y contraste óptimo.
"""
import pygame
import sys
from core.db import Database
from core.evaluator import CodeEvaluator
from core.ui_theme import (
    DARK_BG, PANEL_BG, PANEL_BORDER, CYAN, MAGENTA, NEON_GREEN, NEON_YELLOW,
    NEON_ORANGE, TEXT_WHITE, TEXT_MUTED, RED_ALERT, BLUE_SHIELD,
    get_fonts, draw_panel, draw_bar, draw_button
)

def wrap_text(text, font, max_width):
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

DUNGEON_MAP = [
    "####################",
    "#P...#.......#.....#",
    "#.##.#.#####.#.###.#",
    "#..#...#...#...#C#.#",
    "##.#####.K.#####.#.#",
    "#........#.......#.#",
    "#.######.#######.#.#",
    "#.#....#.#.....#.#.#",
    "#.#.##.#.#.###.#.#.#",
    "#...#C.#...#E#...#.#",
    "#####.###.##K#####.#",
    "#.......#..........#",
    "#.#####.############",
    "####################"
]

class AlgoDungeonGame:
    def __init__(self, screen=None):
        if screen is None:
            pygame.init()
            pygame.display.set_caption("CyberKernel: AlgoDungeon - Explorador de Mazmorras")
            self.screen_width = 1000
            self.screen_height = 680
            self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
            self.owns_display = True
        else:
            self.screen = screen
            self.screen_width, self.screen_height = screen.get_size()
            self.owns_display = False

        self.clock = pygame.time.Clock()
        self.title_font, self.main_font, self.code_font, self.small_font = get_fonts()
        self.db = Database()

        # Dimensiones del tile
        self.tile_size = 42
        self.offset_x = (self.screen_width - (20 * self.tile_size)) // 2
        self.offset_y = 75

        self.map_grid = [list(row) for row in DUNGEON_MAP]
        self.player_x, self.player_y = 1, 1

        self.ram = 100
        self.max_ram = 100
        self.items_collected = 0
        self.total_items = 2

        self.active_puzzle = None
        self.puzzle_input = ""
        self.puzzle_timer = 0
        self.pending_gate_coord = None

        self.game_over = False
        self.victory = False

    def trigger_puzzle(self, gate_x, gate_y):
        self.pending_gate_coord = (gate_x, gate_y)
        self.puzzle_timer = 60 * 45 # 45 segundos
        self.puzzle_input = ""
        self.active_puzzle = {
            "title": "DESAFÍO ALGORÍTMICO: COMPLEJIDAD Y ORDENAMIENTO",
            "desc": "Completa el código para ordenar la lista 'nums = [5, 2, 8, 1]' de menor a mayor en Python.",
            "target": "nums.sort()",
            "alt_target": "sorted(nums)",
            "hint": "Escribe: nums.sort() o sorted(nums)"
        }

    def check_puzzle_solution(self):
        clean_in = self.puzzle_input.strip()
        if clean_in in [self.active_puzzle["target"], self.active_puzzle["alt_target"]]:
            gx, gy = self.pending_gate_coord
            self.map_grid[gy][gx] = '.'
            self.active_puzzle = None
            self.db.record_victory("dungeon", 80)
        else:
            self.ram = max(0, self.ram - 25)
            self.active_puzzle = None
            if self.ram <= 0:
                self.game_over = True

    def move_player(self, dx, dy):
        if self.active_puzzle or self.game_over:
            return

        nx = self.player_x + dx
        ny = self.player_y + dy

        if 0 <= ny < len(self.map_grid) and 0 <= nx < len(self.map_grid[0]):
            target = self.map_grid[ny][nx]

            if target == '#':
                return
            elif target == 'K':
                self.trigger_puzzle(nx, ny)
                return
            elif target == 'C':
                self.items_collected += 1
                self.map_grid[ny][nx] = '.'
                self.db.add_xp(40)
            elif target == 'E':
                self.victory = True
                self.game_over = True
                self.db.record_victory("dungeon", 200)

            self.player_x = nx
            self.player_y = ny

    def render(self):
        self.screen.fill(DARK_BG)
        w = self.screen_width

        # 1. Cabecera y HUD Superior
        draw_panel(self.screen, (24, 12, w - 48, 56), border_color=NEON_YELLOW)
        t_txt = self.title_font.render("ALGODUNGEON // LABERINTO DE BUGS & ALGORITMOS", True, NEON_YELLOW)
        self.screen.blit(t_txt, (42, 18))
        stats_txt = self.main_font.render(
            f"RAM: {self.ram}/{self.max_ram}   |   Items: {self.items_collected}/{self.total_items}   |   Movimiento: WASD o Flechas", 
            True, TEXT_WHITE
        )
        self.screen.blit(stats_txt, (480, 26))

        # 2. Render de la Mazmorra
        for r_idx, row in enumerate(self.map_grid):
            for c_idx, cell in enumerate(row):
                rx = self.offset_x + c_idx * self.tile_size
                ry = self.offset_y + r_idx * self.tile_size
                rect = (rx, ry, self.tile_size, self.tile_size)

                if cell == '#':
                    pygame.draw.rect(self.screen, (26, 32, 58), rect)
                    pygame.draw.rect(self.screen, (45, 58, 98), rect, 1)
                elif cell == '.':
                    pygame.draw.rect(self.screen, (14, 18, 34), rect)
                    pygame.draw.rect(self.screen, (22, 28, 48), rect, 1)
                elif cell == 'K':
                    pygame.draw.rect(self.screen, (45, 20, 30), rect)
                    pygame.draw.rect(self.screen, RED_ALERT, rect, 2)
                    k_txt = self.small_font.render("WALL", True, RED_ALERT)
                    self.screen.blit(k_txt, (rx + 4, ry + 12))
                elif cell == 'C':
                    pygame.draw.rect(self.screen, (18, 40, 35), rect)
                    pygame.draw.rect(self.screen, NEON_GREEN, rect, 2)
                    c_txt = self.small_font.render("DATA", True, NEON_GREEN)
                    self.screen.blit(c_txt, (rx + 4, ry + 12))
                elif cell == 'E':
                    pygame.draw.rect(self.screen, (20, 50, 70), rect)
                    pygame.draw.rect(self.screen, CYAN, rect, 3)
                    e_txt = self.small_font.render("ROOT", True, CYAN)
                    self.screen.blit(e_txt, (rx + 4, ry + 12))

        # 3. Avatar del Jugador
        px = self.offset_x + self.player_x * self.tile_size
        py = self.offset_y + self.player_y * self.tile_size
        pygame.draw.circle(self.screen, CYAN, (px + self.tile_size // 2, py + self.tile_size // 2), 15)
        pygame.draw.circle(self.screen, TEXT_WHITE, (px + self.tile_size // 2, py + self.tile_size // 2), 7)

        # 4. Modal de Puzzle Activo
        if self.active_puzzle:
            self.puzzle_timer -= 1
            if self.puzzle_timer <= 0:
                self.check_puzzle_solution()

            overlay = pygame.Surface((w, self.screen_height), pygame.SRCALPHA)
            overlay.fill((5, 10, 24, 225))
            self.screen.blit(overlay, (0, 0))

            pr = ((w - 640) // 2, 170, 640, 340)
            draw_panel(self.screen, pr, border_color=NEON_YELLOW, bg_color=PANEL_BG)

            title_s = self.main_font.render(self.active_puzzle["title"], True, NEON_YELLOW)
            self.screen.blit(title_s, (pr[0] + 32, pr[1] + 28))

            desc_lines = wrap_text(self.active_puzzle["desc"], self.main_font, 576)
            for d_idx, dl in enumerate(desc_lines):
                self.screen.blit(self.main_font.render(dl, True, TEXT_WHITE), (pr[0] + 32, pr[1] + 65 + d_idx * 24))

            secs = self.puzzle_timer // 60
            timer_s = self.main_font.render(f"Tiempo Restante: {secs} segundos", True, RED_ALERT if secs < 10 else NEON_GREEN)
            self.screen.blit(timer_s, (pr[0] + 32, pr[1] + 120))

            # Caja de texto interactiva
            in_rect = (pr[0] + 32, pr[1] + 160, 576, 46)
            draw_panel(self.screen, in_rect, border_color=CYAN, bg_color=(10, 14, 28))
            cursor_str = "_" if (pygame.time.get_ticks() // 350) % 2 == 0 else ""
            txt_in = self.code_font.render(self.puzzle_input + cursor_str, True, CYAN)
            self.screen.blit(txt_in, (pr[0] + 46, pr[1] + 172))

            hint_s = self.small_font.render(f"Pista didáctica: {self.active_puzzle['hint']}", True, TEXT_MUTED)
            self.screen.blit(hint_s, (pr[0] + 32, pr[1] + 225))

            m_pos = pygame.mouse.get_pos()
            btn_sub = pygame.Rect(pr[0] + 180, pr[1] + 265, 280, 48)
            draw_button(self.screen, btn_sub, "DESBLOQUEAR COMPUERTA", self.main_font, is_hovered=btn_sub.collidepoint(m_pos), base_color=NEON_GREEN)

        # 5. Modal de Fin de Juego
        if self.game_over:
            overlay = pygame.Surface((w, self.screen_height), pygame.SRCALPHA)
            overlay.fill((5, 8, 18, 220))
            self.screen.blit(overlay, (0, 0))
            modal_r = ((w - 520) // 2, 200, 520, 260)
            res_col = NEON_GREEN if self.victory else RED_ALERT
            draw_panel(self.screen, modal_r, border_color=res_col, bg_color=PANEL_BG)

            msg_title = "¡LABERINTO PURGADO!" if self.victory else "ATRAPADO EN EL BUG"
            v_txt = self.title_font.render(msg_title, True, res_col)
            self.screen.blit(v_txt, (modal_r[0] + 80, modal_r[1] + 35))

            sub_msg = "+200 XP Registrados en el Kernel de Maestría." if self.victory else "Tu memoria RAM cayó a 0 ante los glitches del mapa."
            s_lines = wrap_text(sub_msg, self.main_font, 460)
            for s_idx, sl in enumerate(s_lines):
                self.screen.blit(self.main_font.render(sl, True, TEXT_WHITE), (modal_r[0] + 30, modal_r[1] + 90 + s_idx * 24))

            m_pos = pygame.mouse.get_pos()
            retry_btn = pygame.Rect(modal_r[0] + 130, modal_r[1] + 175, 260, 48)
            draw_button(self.screen, retry_btn, "REINTENTAR / CONTINUAR", self.main_font, is_hovered=retry_btn.collidepoint(m_pos), base_color=res_col)

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

                    elif self.game_over:
                        if event.key in [pygame.K_r, pygame.K_RETURN]:
                            self.__init__(self.screen)

                    elif self.active_puzzle:
                        if event.key == pygame.K_RETURN:
                            self.check_puzzle_solution()
                        elif event.key == pygame.K_BACKSPACE:
                            self.puzzle_input = self.puzzle_input[:-1]
                        elif event.unicode and event.unicode.isprintable():
                            self.puzzle_input += event.unicode
                    else:
                        if event.key in [pygame.K_UP, pygame.K_w]:
                            self.move_player(0, -1)
                        elif event.key in [pygame.K_DOWN, pygame.K_s]:
                            self.move_player(0, 1)
                        elif event.key in [pygame.K_LEFT, pygame.K_a]:
                            self.move_player(-1, 0)
                        elif event.key in [pygame.K_RIGHT, pygame.K_d]:
                            self.move_player(1, 0)

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    m_pos = pygame.mouse.get_pos()
                    if self.game_over:
                        retry_btn = pygame.Rect((self.screen_width - 520) // 2 + 130, 375, 260, 48)
                        if retry_btn.collidepoint(m_pos):
                            self.__init__(self.screen)
                    elif self.active_puzzle:
                        btn_sub = pygame.Rect((self.screen_width - 640) // 2 + 180, 435, 280, 48)
                        if btn_sub.collidepoint(m_pos):
                            self.check_puzzle_solution()

            self.render()

        if self.owns_display:
            pygame.quit()

if __name__ == "__main__":
    game = AlgoDungeonGame()
    game.run()
