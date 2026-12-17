"""
VERSIÓN 2: PyCombat - Duelos Tácticos de Código & Tracebacks (ALTA LEGIBILIDAD)
RPG de combate por turnos con terminal de código Python interactiva.
Tipografía nítida, texto con envoltura dinámica (sin cortes) y contraste óptimo.
"""
import pygame
import sys
from core.db import Database
from core.evaluator import CodeEvaluator
from core.challenges import CHALLENGES
from core.ui_theme import (
    DARK_BG, PANEL_BG, PANEL_BORDER, CYAN, MAGENTA, NEON_GREEN, NEON_YELLOW,
    NEON_ORANGE, TEXT_WHITE, TEXT_MUTED, RED_ALERT, BLUE_SHIELD,
    get_fonts, draw_cyber_grid, draw_panel, draw_bar, draw_button
)

def wrap_text(text, font, max_width):
    """Envoltura de texto dinámica para evitar cortes en bordes."""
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

class PyCombatGame:
    def __init__(self, screen=None):
        if screen is None:
            pygame.init()
            pygame.display.set_caption("CyberKernel: PyCombat - Duelos de Código & Tracebacks")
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

        # Lista de batallas por sectores
        self.battle_keys = ["sec0_ch1", "sec0_ch2", "sec1_ch1", "sec2_ch1", "sec3_ch1", "sec4_ch1"]
        self.current_battle_idx = 0

        # Stats del Jugador
        self.max_ram = 100
        self.ram = 100

        # Estado del reto actual
        self.load_current_challenge()

        # Feedback & Animaciones
        self.feedback_msg = "Terminal activa. Escribe tu código y pulsa [COMPILAR Y ATACAR] o presiona Ctrl+Enter."
        self.feedback_color = TEXT_WHITE
        self.boss_lore_quote = None
        self.shake_frames = 0
        self.game_over = False
        self.victory = False

    def load_current_challenge(self):
        c_key = self.battle_keys[self.current_battle_idx]
        self.challenge = CHALLENGES[c_key]
        self.boss_name = f"{self.challenge['enemy'].upper()} [SECTOR {self.challenge['sector']}]"
        self.boss_max_hp = 100
        self.boss_hp = 100
        self.lines = self.challenge["starter_code"].strip().split("\n")
        self.cursor_line = len(self.lines) - 1
        self.cursor_col = len(self.lines[-1]) if self.lines else 0
        self.boss_lore_quote = None

    def execute_solution(self):
        code_str = "\n".join(self.lines)
        test_type = self.challenge.get("test_type", "variables")

        if test_type == "function":
            res = CodeEvaluator.execute_and_test(
                user_code=code_str,
                test_cases=self.challenge["tests"],
                required_nodes=self.challenge.get("required_nodes"),
                function_name=self.challenge["func_name"]
            )
        elif test_type == "variables":
            res = CodeEvaluator.execute_and_test(
                user_code=code_str,
                test_cases=self.challenge["tests"],
                required_nodes=self.challenge.get("required_nodes"),
                function_name=None
            )
        else: # Class test
            res = CodeEvaluator.execute_and_test(
                user_code=code_str,
                test_cases=[],
                required_nodes=["ClassDef"],
                function_name=None
            )

        if res["success"]:
            # Daño al Boss
            self.boss_hp = max(0, self.boss_hp - 50)
            self.feedback_msg = f"¡IMPACTO CRÍTICO! {res['details']}"
            self.feedback_color = NEON_GREEN
            self.boss_lore_quote = None
            self.db.log_challenge(self.challenge["id"], "Combat Battle", code_str, "SUCCESS")

            if self.boss_hp <= 0:
                self.feedback_msg = f"¡{self.boss_name} HA SIDO DEPURADO!"
                self.db.record_victory("battles", 150)
                if self.current_battle_idx + 1 < len(self.battle_keys):
                    self.current_battle_idx += 1
                    self.load_current_challenge()
                else:
                    self.victory = True
                    self.game_over = True
        else:
            # Contraataque por Traceback
            self.shake_frames = 8
            lore = res["lore"]
            dmg = lore.get("damage", 20)
            self.ram = max(0, self.ram - dmg)
            self.boss_lore_quote = f"[{lore['name']}]: {lore['boss_quote']}"
            self.feedback_msg = f"FALLO: {res['details']}"
            self.feedback_color = RED_ALERT
            self.db.log_challenge(self.challenge["id"], "Combat Battle", code_str, "FAILED", res["details"])

            if self.ram <= 0:
                self.game_over = True
                self.victory = False

    def handle_text_input(self, event):
        if event.key == pygame.K_RETURN:
            curr = self.lines[self.cursor_line]
            before = curr[:self.cursor_col]
            after = curr[self.cursor_col:]
            self.lines[self.cursor_line] = before
            indent = "    " if before.strip().endswith(":") else ""
            self.lines.insert(self.cursor_line + 1, indent + after)
            self.cursor_line += 1
            self.cursor_col = len(indent)

        elif event.key == pygame.K_BACKSPACE:
            if self.cursor_col > 0:
                curr = self.lines[self.cursor_line]
                self.lines[self.cursor_line] = curr[:self.cursor_col - 1] + curr[self.cursor_col:]
                self.cursor_col -= 1
            elif self.cursor_line > 0:
                prev_line = self.lines[self.cursor_line - 1]
                curr_line = self.lines.pop(self.cursor_line)
                self.cursor_line -= 1
                self.cursor_col = len(prev_line)
                self.lines[self.cursor_line] = prev_line + curr_line

        elif event.key == pygame.K_TAB:
            curr = self.lines[self.cursor_line]
            self.lines[self.cursor_line] = curr[:self.cursor_col] + "    " + curr[self.cursor_col:]
            self.cursor_col += 4

        elif event.key == pygame.K_UP:
            if self.cursor_line > 0:
                self.cursor_line -= 1
                self.cursor_col = min(self.cursor_col, len(self.lines[self.cursor_line]))

        elif event.key == pygame.K_DOWN:
            if self.cursor_line < len(self.lines) - 1:
                self.cursor_line += 1
                self.cursor_col = min(self.cursor_col, len(self.lines[self.cursor_line]))

        elif event.key == pygame.K_LEFT:
            if self.cursor_col > 0:
                self.cursor_col -= 1

        elif event.key == pygame.K_RIGHT:
            if self.cursor_col < len(self.lines[self.cursor_line]):
                self.cursor_col += 1

        elif event.unicode and event.unicode.isprintable():
            curr = self.lines[self.cursor_line]
            self.lines[self.cursor_line] = curr[:self.cursor_col] + event.unicode + curr[self.cursor_col:]
            self.cursor_col += 1

    def render(self):
        shake_x, shake_y = 0, 0
        if self.shake_frames > 0:
            import random
            shake_x = random.randint(-4, 4)
            shake_y = random.randint(-4, 4)
            self.shake_frames -= 1

        draw_cyber_grid(self.screen, pygame.time.get_ticks())
        w = self.screen_width

        # 1. Cabecera
        draw_panel(self.screen, (24 + shake_x, 14 + shake_y, w - 48, 64), border_color=MAGENTA)
        t_txt = self.title_font.render("PYCOMBAT // DUELOS DE CÓDIGO & TRACEBACKS", True, MAGENTA)
        self.screen.blit(t_txt, (42 + shake_x, 22 + shake_y))
        bat_info = self.main_font.render(f"Batalla {self.current_battle_idx + 1} de {len(self.battle_keys)}   |   Sector {self.challenge['sector']}", True, TEXT_WHITE)
        self.screen.blit(bat_info, (42 + shake_x, 50 + shake_y))

        # 2. Escenario de Batalla (Paneles de Vida)
        half_w = (w - 60) // 2
        # Jugador (Izquierda)
        draw_panel(self.screen, (24 + shake_x, 86 + shake_y, half_w, 150), border_color=CYAN)
        p_name = self.main_font.render("CIPHER [HACKER RENEGADO]", True, CYAN)
        self.screen.blit(p_name, (42 + shake_x, 96 + shake_y))
        draw_bar(self.screen, 42 + shake_x, 126 + shake_y, half_w - 36, 26, self.ram, self.max_ram, fg_color=NEON_GREEN, label="RAM SALUD")
        
        status_txt = self.small_font.render("Estado: Sistema Operativo Estable", True, TEXT_WHITE)
        self.screen.blit(status_txt, (42 + shake_x, 162 + shake_y))

        # Enemigo (Derecha)
        draw_panel(self.screen, (36 + half_w + shake_x, 86 + shake_y, half_w, 150), border_color=RED_ALERT)
        e_name = self.main_font.render(self.boss_name, True, RED_ALERT)
        self.screen.blit(e_name, (54 + half_w + shake_x, 96 + shake_y))
        draw_bar(self.screen, 54 + half_w + shake_x, 126 + shake_y, half_w - 36, 26, self.boss_hp, self.boss_max_hp, fg_color=RED_ALERT, label="KERNEL CORRUPTO")

        if self.boss_lore_quote:
            q_lbl = self.small_font.render("CONTRAATAQUE DEPURADOR:", True, NEON_YELLOW)
            self.screen.blit(q_lbl, (54 + half_w + shake_x, 160 + shake_y))
            q_words = self.boss_lore_quote[:65] + "..." if len(self.boss_lore_quote) > 65 else self.boss_lore_quote
            q_txt = self.small_font.render(q_words, True, TEXT_WHITE)
            self.screen.blit(q_txt, (54 + half_w + shake_x, 180 + shake_y))
        else:
            idle_txt = self.small_font.render("Amenaza activa: Esperando resolución de protocolo...", True, TEXT_MUTED)
            self.screen.blit(idle_txt, (54 + half_w + shake_x, 165 + shake_y))

        # 3. Panel de Misión / Enunciado con Envoltura Completa
        draw_panel(self.screen, (24, 244, w - 48, 106), border_color=NEON_YELLOW, bg_color=(18, 24, 44))
        ch_title = self.main_font.render(f"OBJETIVO: {self.challenge['title']}", True, NEON_YELLOW)
        self.screen.blit(ch_title, (42, 252))

        # Renderizar descripción completa sin cortes
        raw_desc = self.challenge["description"]
        desc_lines = []
        for paragraph in raw_desc.split("\n"):
            desc_lines.extend(wrap_text(paragraph, self.small_font, w - 84))

        for idx, d_line in enumerate(desc_lines[:3]):
            d_surf = self.small_font.render(d_line, True, TEXT_WHITE)
            self.screen.blit(d_surf, (42, 278 + idx * 22))

        # 4. Consola de Código Interactiva
        draw_panel(self.screen, (24, 358, w - 48, 240), border_color=CYAN, bg_color=(10, 14, 26))
        c_head = self.small_font.render("TERMINAL DE INYECCIÓN PYTHON [Edita tu solución aquí | Teclas: Enter, Tab, Flechas | Ctrl+Enter para compilar]", True, CYAN)
        self.screen.blit(c_head, (42, 368))

        code_y = 398
        # Mostrar las últimas 7 líneas con buena separación
        display_lines = self.lines[-7:]
        start_idx = len(self.lines) - len(display_lines)

        for i, line in enumerate(display_lines):
            line_idx = start_idx + i
            num_surf = self.code_font.render(f"{line_idx+1:2d} |", True, (90, 110, 150))
            self.screen.blit(num_surf, (42, code_y))

            # Resaltado básico
            col = CYAN if line.strip().startswith(("def ", "class ", "return", "import")) else TEXT_WHITE
            line_surf = self.code_font.render(line, True, col)
            self.screen.blit(line_surf, (86, code_y))

            # Cursor parpadeante
            if line_idx == self.cursor_line and (pygame.time.get_ticks() // 350) % 2 == 0:
                cursor_x = 86 + self.code_font.size(line[:self.cursor_col])[0]
                pygame.draw.line(self.screen, NEON_GREEN, (cursor_x, code_y + 2), (cursor_x, code_y + 20), 2)

            code_y += 24

        # 5. Barra Inferior de Feedback y Botón de Ataque
        f_surf = self.main_font.render(self.feedback_msg[:75], True, self.feedback_color)
        self.screen.blit(f_surf, (42, 620))

        mouse_pos = pygame.mouse.get_pos()
        exec_btn = pygame.Rect(w - 264, 608, 240, 46)
        draw_button(self.screen, exec_btn, "COMPILAR Y ATACAR", self.main_font, is_hovered=exec_btn.collidepoint(mouse_pos), base_color=NEON_GREEN)

        # Modal Game Over o Victoria
        if self.game_over:
            overlay = pygame.Surface((w, self.screen_height), pygame.SRCALPHA)
            overlay.fill((5, 8, 18, 220))
            self.screen.blit(overlay, (0, 0))
            modal_r = ((w - 520) // 2, 200, 520, 260)
            res_col = NEON_GREEN if self.victory else RED_ALERT
            draw_panel(self.screen, modal_r, border_color=res_col, bg_color=PANEL_BG)

            msg_title = "¡CAMPUS RECONQUISTADO!" if self.victory else "KERNEL PANIC"
            v_txt = self.title_font.render(msg_title, True, res_col)
            self.screen.blit(v_txt, (modal_r[0] + 60, modal_r[1] + 35))

            sub_msg = "Has depurado exitosamente todas las anomalías de código." if self.victory else "La excepción ha consumido la memoria RAM del sistema."
            s_lines = wrap_text(sub_msg, self.main_font, 460)
            for s_idx, sl in enumerate(s_lines):
                self.screen.blit(self.main_font.render(sl, True, TEXT_WHITE), (modal_r[0] + 30, modal_r[1] + 90 + s_idx * 24))

            retry_btn = pygame.Rect(modal_r[0] + 130, modal_r[1] + 175, 260, 48)
            draw_button(self.screen, retry_btn, "REINTENTAR / CONTINUAR", self.main_font, is_hovered=retry_btn.collidepoint(mouse_pos), base_color=res_col)

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            self.clock.tick(60)
            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif self.game_over:
                        if event.key in [pygame.K_r, pygame.K_RETURN]:
                            self.__init__(self.screen)
                    else:
                        mods = pygame.key.get_mods()
                        if event.key == pygame.K_RETURN and (mods & pygame.KMOD_CTRL):
                            self.execute_solution()
                        else:
                            self.handle_text_input(event)

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.game_over:
                        retry_btn = pygame.Rect((self.screen_width - 520) // 2 + 130, 375, 260, 48)
                        if retry_btn.collidepoint(mouse_pos):
                            self.__init__(self.screen)
                    else:
                        exec_btn = pygame.Rect(self.screen_width - 264, 608, 240, 46)
                        if exec_btn.collidepoint(mouse_pos):
                            self.execute_solution()

            self.render()

        if self.owns_display:
            pygame.quit()

if __name__ == "__main__":
    game = PyCombatGame()
    game.run()
