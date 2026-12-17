"""
VERSIÓN 1: PyDeck - The Code Deckbuilder (ALTA LEGIBILIDAD)
Juego de rol de cartas de Python y construcción de combos.
Tipografía limpia, tarjetas con diseño espacioso, sin scanlines y con texto nítido.
"""
import pygame
import sys
import random
from core.db import Database
from core.ui_theme import (
    DARK_BG, PANEL_BG, PANEL_BORDER, CYAN, MAGENTA, NEON_GREEN, NEON_YELLOW,
    NEON_ORANGE, TEXT_WHITE, TEXT_MUTED, RED_ALERT, BLUE_SHIELD,
    get_fonts, draw_cyber_grid, draw_panel, draw_bar, draw_button
)

def wrap_text(text, font, max_width):
    """Envoltura de texto dinámica."""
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

# Catálogo de Cartas de Python
CARDS_CATALOG = [
    {
        "id": "for_loop",
        "name": "for i in range():",
        "type": "ATAQUE",
        "cost": 1,
        "damage": 12,
        "shield": 0,
        "desc": "Itera y ataca: Inflige 12 de daño al Daemon.",
        "color": CYAN
    },
    {
        "id": "list_comp",
        "name": "[x*2 for x in data]",
        "type": "CRÍTICO",
        "cost": 2,
        "damage": 26,
        "shield": 0,
        "desc": "Comprensión veloz: 26 de daño masivo al Kernel.",
        "color": MAGENTA
    },
    {
        "id": "try_except",
        "name": "try ... except:",
        "type": "DEFENSA",
        "cost": 1,
        "damage": 0,
        "shield": 18,
        "desc": "Escudo de excepciones: Otorga 18 de blindaje RAM.",
        "color": BLUE_SHIELD
    },
    {
        "id": "lambda_func",
        "name": "lambda x: x + 1",
        "type": "VELOZ",
        "cost": 0,
        "damage": 7,
        "shield": 0,
        "desc": "Función anónima O(1): 7 de daño instantáneo sin costo.",
        "color": NEON_GREEN
    },
    {
        "id": "dict_lookup",
        "name": "data.get(k, default)",
        "type": "HÍBRIDO",
        "cost": 1,
        "damage": 10,
        "shield": 8,
        "desc": "Búsqueda O(1): 10 de daño y 8 de blindaje.",
        "color": NEON_YELLOW
    },
    {
        "id": "recursion_burst",
        "name": "def solve(n):",
        "type": "POTENTE",
        "cost": 3,
        "damage": 42,
        "shield": 0,
        "desc": "Invocación recursiva: 42 de daño demoledor.",
        "color": NEON_ORANGE
    },
    {
        "id": "gc_collect",
        "name": "import gc; gc.collect()",
        "type": "CURA",
        "cost": 1,
        "damage": 0,
        "shield": 0,
        "heal": 15,
        "desc": "Recolector de basura: Restaura 15 de RAM física.",
        "color": NEON_GREEN
    }
]

class PyDeckGame:
    def __init__(self, screen=None):
        if screen is None:
            pygame.init()
            pygame.display.set_caption("CyberKernel: PyDeck - Code Deckbuilder")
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

        # Stats del Jugador
        self.max_ram = 100
        self.ram = 100
        self.shield = 0
        self.max_cpu = 3
        self.cpu = 3

        # Baraja, Mano y Descarte
        self.deck = []
        self.hand = []
        self.discard = []
        self.build_starter_deck()

        # Enemigo (Boss Daemon)
        self.boss_name = "DAEMON: HYDRA-ARRAY [SECTOR 2]"
        self.boss_max_hp = 120
        self.boss_hp = 120
        self.boss_intent = "IndexError Spike (18 de daño)"
        self.boss_intent_val = 18

        # Estado del juego
        self.turn = 1
        self.is_player_turn = True
        self.game_over = False
        self.victory = False
        self.combat_log = ["¡Infiltración iniciada! Roba tu mano de cartas de Python."]

        self.draw_hand(4)

    def build_starter_deck(self):
        self.deck = [
            CARDS_CATALOG[0].copy(), CARDS_CATALOG[0].copy(), CARDS_CATALOG[0].copy(),
            CARDS_CATALOG[1].copy(), CARDS_CATALOG[1].copy(),
            CARDS_CATALOG[2].copy(), CARDS_CATALOG[2].copy(),
            CARDS_CATALOG[3].copy(), CARDS_CATALOG[3].copy(),
            CARDS_CATALOG[4].copy(), CARDS_CATALOG[4].copy(),
            CARDS_CATALOG[6].copy()
        ]
        random.shuffle(self.deck)

    def draw_hand(self, count=4):
        for _ in range(count):
            if not self.deck:
                if self.discard:
                    self.deck = self.discard[:]
                    self.discard.clear()
                    random.shuffle(self.deck)
                else:
                    break
            if self.deck:
                self.hand.append(self.deck.pop())

    def play_card(self, index):
        if not self.is_player_turn or self.game_over:
            return

        if 0 <= index < len(self.hand):
            card = self.hand[index]
            if self.cpu >= card["cost"]:
                self.cpu -= card["cost"]
                card = self.hand.pop(index)
                self.discard.append(card)

                dmg = card.get("damage", 0)
                shld = card.get("shield", 0)
                heal = card.get("heal", 0)

                if dmg > 0:
                    self.boss_hp = max(0, self.boss_hp - dmg)
                    self.combat_log.append(f"Jugaste '{card['name']}': Infligiste {dmg} daño.")
                if shld > 0:
                    self.shield += shld
                    self.combat_log.append(f"Blindaje activo: +{shld} escudo.")
                if heal > 0:
                    self.ram = min(self.max_ram, self.ram + heal)
                    self.combat_log.append(f"Garbage Collector: +{heal} RAM restaurada.")

                if self.boss_hp <= 0:
                    self.victory = True
                    self.game_over = True
                    self.combat_log.append("¡DAEMON ELIMINADO! Sector pacificado.")
                    self.db.record_victory("cards", 150)
            else:
                self.combat_log.append("¡Insuficientes ciclos de CPU para esa carta!")

    def end_player_turn(self):
        if not self.is_player_turn or self.game_over:
            return
        
        self.is_player_turn = False
        self.combat_log.append("--- Turno del Daemon ---")

        self.discard.extend(self.hand)
        self.hand.clear()

        # Acción del enemigo
        raw_damage = self.boss_intent_val
        actual_damage = max(0, raw_damage - self.shield)
        self.shield = max(0, self.shield - raw_damage)
        self.ram = max(0, self.ram - actual_damage)

        self.combat_log.append(f"El Daemon lanza {self.boss_intent}! Daño recibido: {actual_damage}")

        if self.ram <= 0:
            self.game_over = True
            self.victory = False
            self.combat_log.append("SYSTEM CRASH: Tu RAM ha sido saturada. Game Over.")
            return

        # Siguiente turno
        self.turn += 1
        self.cpu = self.max_cpu
        self.draw_hand(4)
        self.is_player_turn = True

        boss_moves = [
            ("IndexError Spike", 16),
            ("KeyError Strike", 22),
            ("TypeError Injection", 26),
            ("Memory Leak Glitch", 14)
        ]
        next_move = random.choice(boss_moves)
        self.boss_intent = f"{next_move[0]} ({next_move[1]} de daño)"
        self.boss_intent_val = next_move[1]

    def render(self):
        draw_cyber_grid(self.screen, pygame.time.get_ticks())
        w = self.screen_width

        # 1. Cabecera
        draw_panel(self.screen, (24, 14, w - 48, 64), border_color=CYAN)
        title_txt = self.title_font.render("PYDECK // CODE DECKBUILDER", True, CYAN)
        self.screen.blit(title_txt, (42, 22))

        player_info = self.db.get_player()
        info_txt = self.main_font.render(
            f"Hacker: {player_info['handle']}   |   Nivel: {player_info['level']}   |   Turno: {self.turn}", 
            True, TEXT_WHITE
        )
        self.screen.blit(info_txt, (42, 50))

        # 2. Paneles Superiores (Jugador vs Boss)
        half_w = (w - 60) // 2

        # Panel del Jugador
        draw_panel(self.screen, (24, 86, half_w, 210), border_color=CYAN)
        p_title = self.main_font.render("ESTADO DEL CIPHER [JUGADOR]", True, CYAN)
        self.screen.blit(p_title, (42, 98))
        draw_bar(self.screen, 42, 126, half_w - 36, 26, self.ram, self.max_ram, fg_color=NEON_GREEN, label="RAM SALUD")
        draw_bar(self.screen, 42, 160, half_w - 36, 22, self.shield, 50, fg_color=BLUE_SHIELD, label="BLINDAJE RAM")

        # CPU Cycles
        cpu_lbl = self.main_font.render(f"Ciclos CPU: {self.cpu} / {self.max_cpu}", True, NEON_YELLOW)
        self.screen.blit(cpu_lbl, (42, 196))
        for c in range(self.max_cpu):
            col = NEON_YELLOW if c < self.cpu else (60, 70, 95)
            pygame.draw.circle(self.screen, col, (200 + c * 30, 206), 10)
            pygame.draw.circle(self.screen, TEXT_WHITE, (200 + c * 30, 206), 10, 2)

        m_info = self.small_font.render(f"Mazo restante: {len(self.deck)} cartas   |   Pila de descarte: {len(self.discard)} cartas", True, TEXT_MUTED)
        self.screen.blit(m_info, (42, 260))

        # Panel del Boss
        draw_panel(self.screen, (36 + half_w, 86, half_w, 210), border_color=MAGENTA)
        boss_title = self.main_font.render(self.boss_name, True, MAGENTA)
        self.screen.blit(boss_title, (54 + half_w, 98))
        draw_bar(self.screen, 54 + half_w, 126, half_w - 36, 26, self.boss_hp, self.boss_max_hp, fg_color=RED_ALERT, label="INTEGRIDAD DAEMON")

        intent_lbl = self.small_font.render("Próximo ataque programado del Boss:", True, TEXT_WHITE)
        self.screen.blit(intent_lbl, (54 + half_w, 168))
        intent_txt = self.main_font.render(f"> {self.boss_intent}", True, NEON_YELLOW)
        self.screen.blit(intent_txt, (54 + half_w, 192))

        b_sub = self.small_font.render("Usa cartas defensivas para blindar tu memoria antes de finalizar el turno.", True, TEXT_MUTED)
        self.screen.blit(b_sub, (54 + half_w, 260))

        # 3. Terminal de Log de Combate
        draw_panel(self.screen, (24, 306, w - 48, 80), border_color=(70, 90, 140), bg_color=(14, 18, 32))
        log_y = 314
        for msg in self.combat_log[-3:]:
            log_col = NEON_GREEN if "daño" in msg else (TEXT_WHITE if "Jugaste" in msg else NEON_ORANGE)
            ltxt = self.small_font.render(f"> {msg}", True, log_col)
            self.screen.blit(ltxt, (42, log_y))
            log_y += 22

        # 4. Mano de Cartas en la Parte Inferior
        mouse_pos = pygame.mouse.get_pos()
        card_w = 200
        card_h = 240
        start_x = 24
        card_y = 398

        for i, card in enumerate(self.hand):
            cx = start_x + i * (card_w + 14)
            cr = pygame.Rect(cx, card_y, card_w, card_h)
            is_hover = cr.collidepoint(mouse_pos)

            c_bg = (32, 42, 75) if is_hover else PANEL_BG
            draw_panel(self.screen, cr, border_color=card["color"], bg_color=c_bg, border_width=2 if not is_hover else 3)

            # Encabezado de la carta
            num_t = self.small_font.render(f"Tecla [{i+1}]", True, TEXT_MUTED)
            self.screen.blit(num_t, (cx + 12, card_y + 12))
            cost_t = self.main_font.render(f"{card['cost']} CPU", True, NEON_YELLOW)
            self.screen.blit(cost_t, (cx + card_w - 75, card_y + 10))

            # Nombre de la carta (código)
            c_name = self.code_font.render(card["name"][:18], True, card["color"])
            self.screen.blit(c_name, (cx + 12, card_y + 42))

            # Tipo
            type_badge = self.small_font.render(f"Tipo: {card['type']}", True, TEXT_WHITE)
            self.screen.blit(type_badge, (cx + 12, card_y + 70))

            # Descripción de efecto con envoltura dinámica
            desc_lines = wrap_text(card["desc"], self.small_font, card_w - 24)
            for d_idx, dl in enumerate(desc_lines[:3]):
                self.screen.blit(self.small_font.render(dl, True, TEXT_WHITE), (cx + 12, card_y + 98 + d_idx * 20))

            # Botón JUGAR
            play_btn_r = pygame.Rect(cx + 12, card_y + card_h - 48, card_w - 24, 36)
            can_play = self.cpu >= card["cost"]
            btn_txt = "EJECUTAR" if can_play else "SIN CPU"
            btn_col = card["color"] if can_play else (80, 80, 100)
            draw_button(self.screen, play_btn_r, btn_txt, self.main_font, is_hovered=(is_hover and can_play), base_color=btn_col)

        # Botón FIN DE TURNO (A la derecha)
        end_btn_r = pygame.Rect(w - 110, card_y, 86, card_h)
        is_end_hover = end_btn_r.collidepoint(mouse_pos)
        draw_button(self.screen, end_btn_r, "FIN\nTURNO", self.main_font, is_hovered=is_end_hover, base_color=RED_ALERT)

        # Modal Game Over o Victoria
        if self.game_over:
            overlay = pygame.Surface((w, self.screen_height), pygame.SRCALPHA)
            overlay.fill((5, 8, 18, 220))
            self.screen.blit(overlay, (0, 0))
            modal_r = ((w - 520) // 2, 200, 520, 260)
            res_col = NEON_GREEN if self.victory else RED_ALERT
            draw_panel(self.screen, modal_r, border_color=res_col, bg_color=PANEL_BG)

            msg_title = "¡SECTOR DESPEJADO!" if self.victory else "SYSTEM COMPROMISED"
            v_txt = self.title_font.render(msg_title, True, res_col)
            self.screen.blit(v_txt, (modal_r[0] + 80, modal_r[1] + 35))

            sub_msg = "+150 XP y Métricas registradas en SQLite." if self.victory else "El Traceback enemigo saturó tu memoria física."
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
                    elif not self.game_over:
                        if event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]:
                            idx = event.key - pygame.K_1
                            self.play_card(idx)
                        elif event.key == pygame.K_SPACE:
                            self.end_player_turn()
                    else:
                        if event.key in [pygame.K_r, pygame.K_RETURN]:
                            self.__init__(self.screen)

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.game_over:
                        retry_btn = pygame.Rect((self.screen_width - 520) // 2 + 130, 375, 260, 48)
                        if retry_btn.collidepoint(mouse_pos):
                            self.__init__(self.screen)
                    else:
                        card_w = 200
                        card_y = 398
                        for i in range(len(self.hand)):
                            cr = pygame.Rect(24 + i * (card_w + 14), card_y, card_w, 240)
                            if cr.collidepoint(mouse_pos):
                                self.play_card(i)
                                break
                        end_btn = pygame.Rect(self.screen_width - 110, card_y, 86, 240)
                        if end_btn.collidepoint(mouse_pos):
                            self.end_player_turn()

            self.render()

        if self.owns_display:
            pygame.quit()

if __name__ == "__main__":
    game = PyDeckGame()
    game.run()
