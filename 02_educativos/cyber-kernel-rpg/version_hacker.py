"""
VERSIÓN 3: CyberInfiltration - Terminal Hacker & Red de Nodos (ALTA LEGIBILIDAD)
Simulador de consola SSH y mapa de servidores interconectados.
Tipografía de consola nítida, texto con envoltura automática y alto contraste.
"""
import pygame
import sys
from core.db import Database
from core.evaluator import CodeEvaluator
from core.ui_theme import (
    DARK_BG, PANEL_BG, PANEL_BORDER, CYAN, MAGENTA, NEON_GREEN, NEON_YELLOW,
    NEON_ORANGE, TEXT_WHITE, TEXT_MUTED, RED_ALERT, BLUE_SHIELD,
    get_fonts, draw_cyber_grid, draw_panel, draw_button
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

# Nodos de la Red Cibernética
NETWORK_NODES = {
    "NODE_1": {
        "id": "NODE_1",
        "name": "Gateway Externo (Boot-Proxy)",
        "ip": "192.168.0.1",
        "pos": (140, 190),
        "status": "UNLOCKED",
        "connections": ["NODE_2"],
        "challenge": {
            "title": "Bypass de Operadores Aritméticos",
            "desc": "El script del proxy requiere calcular el hash 'llave'. Debe ser el residuo (módulo) de 1024 entre 7.",
            "test_code": "llave = 1024 % 7",
            "tests": [("llave", 2)],
            "hint": "Escribe: inject llave = 1024 % 7"
        }
    },
    "NODE_2": {
        "id": "NODE_2",
        "name": "Firewall Secundario (Loops Gateway)",
        "ip": "10.0.1.42",
        "pos": (350, 150),
        "status": "LOCKED",
        "connections": ["NODE_3", "NODE_4"],
        "challenge": {
            "title": "Bucle de Descifrado",
            "desc": "Genera una lista 'pines' con los números del 1 al 4 usando range() o list comprehension.",
            "test_code": "pines = list(range(1, 5))",
            "tests": [("pines", [1, 2, 3, 4])],
            "hint": "Escribe: inject pines = list(range(1, 5))"
        }
    },
    "NODE_3": {
        "id": "NODE_3",
        "name": "Servidor de Memoria (Data Vault)",
        "ip": "10.0.2.88",
        "pos": (580, 110),
        "status": "LOCKED",
        "connections": ["NODE_5"],
        "challenge": {
            "title": "Diccionario de Tokens de Acceso",
            "desc": "Crea un diccionario 'auth' con clave 'admin' y valor 9999.",
            "test_code": "auth = {'admin': 9999}",
            "tests": [("auth", {"admin": 9999})],
            "hint": "Escribe: inject auth = {'admin': 9999}"
        }
    },
    "NODE_4": {
        "id": "NODE_4",
        "name": "Subestación POO (Object Factory)",
        "ip": "10.0.3.15",
        "pos": (580, 210),
        "status": "LOCKED",
        "connections": ["NODE_5"],
        "challenge": {
            "title": "Sobrecarga de Métodos",
            "desc": "Crea una lista 'metodos' que contenga los strings ['init', 'call', 'repr'].",
            "test_code": "metodos = ['init', 'call', 'repr']",
            "tests": [("metodos", ["init", "call", "repr"])],
            "hint": "Escribe: inject metodos = ['init', 'call', 'repr']"
        }
    },
    "NODE_5": {
        "id": "NODE_5",
        "name": "NÚCLEO MAESTRO (Kernel Core Root)",
        "ip": "127.0.0.1:ROOT",
        "pos": (820, 160),
        "status": "LOCKED",
        "connections": [],
        "challenge": {
            "title": "Inyección Final Root",
            "desc": "Asigna a 'root_access' el resultado booleano de (10 ** 2 == 100 and not False).",
            "test_code": "root_access = True",
            "tests": [("root_access", True)],
            "hint": "Escribe: inject root_access = True"
        }
    }
}

class CyberHackerGame:
    def __init__(self, screen=None):
        if screen is None:
            pygame.init()
            pygame.display.set_caption("CyberKernel: CyberInfiltration - Network Hacker")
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

        self.nodes = {k: v.copy() for k, v in NETWORK_NODES.items()}
        self.current_node_id = "NODE_1"

        self.terminal_history = [
            "CYBER-KERNEL SECURE SHELL v4.2 [ROOTNET]",
            "Escribe 'help' para ver los comandos disponibles.",
            "Conectado a nodo inicial: GATEWAY EXTERNO (192.168.0.1)",
            "------------------------------------------------------------------"
        ]
        self.input_cmd = ""
        self.game_won = False

    def add_history(self, text, max_w=900):
        lines = wrap_text(text, self.code_font, max_w)
        self.terminal_history.extend(lines)

    def process_command(self, cmd_text):
        cmd = cmd_text.strip()
        if not cmd:
            return

        self.add_history(f"> {cmd}")
        parts = cmd.split(" ", 1)
        action = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        curr = self.nodes[self.current_node_id]

        if action == "help":
            self.add_history("COMANDOS DISPONIBLES:")
            self.add_history("  scan            - Escanea el servidor actual y muestra su protocolo de defensa.")
            self.add_history("  cat             - Muestra las especificaciones del archivo de seguridad a vulnerar.")
            self.add_history("  inject <código> - Inyecta código Python para descifrar el firewall (ej: inject x = 5).")
            self.add_history("  connect <id>    - Salta a otro nodo disponible (ej: connect NODE_2).")
            self.add_history("  status          - Muestra la topología completa de servidores comprometidos.")
            self.add_history("  clear           - Limpia el historial de la pantalla.")

        elif action == "clear":
            self.terminal_history = ["Terminal despejada."]

        elif action == "scan":
            self.add_history(f"SCAN {curr['name']} [{curr['ip']}]:")
            self.add_history(f"Estado de Seguridad: {curr['status']}")
            self.add_history(f"Protocolo de Defensa: {curr['challenge']['title']}")
            self.add_history(f"Misión: {curr['challenge']['desc']}")
            self.add_history(f"Pista: {curr['challenge']['hint']}")

        elif action == "cat":
            self.add_history(f"--- REQUISITOS DEL NODO {curr['name']} ---")
            self.add_history(curr['challenge']['desc'])
            self.add_history(f"Pista: {curr['challenge']['hint']}")

        elif action == "inject":
            if not args:
                self.add_history("Error: Debes ingresar código Python. Ej: inject llave = 1024 % 7")
                return

            if curr["status"] == "COMPROMISED":
                self.add_history("Aviso: Este nodo ya se encuentra comprometido y bajo tu control.")
                return

            eval_res = CodeEvaluator.execute_and_test(
                user_code=args,
                test_cases=curr["challenge"]["tests"],
                required_nodes=None,
                function_name=None
            )

            if eval_res["success"]:
                curr["status"] = "COMPROMISED"
                self.add_history(">>> ACCESO CONCEDIDO: Firewall vulnerado exitosamente.")
                self.add_history(f">>> {curr['name']} ha sido comprometido.")
                self.db.record_victory("hacker", 120)

                for neighbor in curr["connections"]:
                    if self.nodes[neighbor]["status"] == "LOCKED":
                        self.nodes[neighbor]["status"] = "UNLOCKED"
                        self.add_history(f">>> Desbloqueado acceso a [{neighbor}]: {self.nodes[neighbor]['name']}")

                if self.current_node_id == "NODE_5":
                    self.game_won = True
                    self.add_history("==================================================================")
                    self.add_history("¡KERNEL ROOT VULNERADO! CONTROL TOTAL DEL SISTEMA OBTENIDO (100%)")
                    self.add_history("==================================================================")
            else:
                self.add_history(f">>> ACCESO DENEGADO: {eval_res['details']}")
                if eval_res.get("lore"):
                    self.add_history(f">>> {eval_res['lore']['boss_quote']}")

        elif action == "connect":
            target = args.strip().upper()
            if not target:
                self.add_history("Uso: connect <NODE_ID> (ejemplo: connect NODE_2)")
            elif target not in self.nodes:
                self.add_history(f"Error: El nodo '{target}' no existe en la red.")
            else:
                target_node = self.nodes[target]
                if target_node["status"] == "LOCKED":
                    self.add_history(f"Error: {target} está BLOQUEADO. Primero debes comprometer los nodos anteriores.")
                else:
                    self.current_node_id = target
                    self.add_history(f"Conexión establecida con {target_node['name']} [{target_node['ip']}].")
                    self.add_history("Escribe 'scan' para inspeccionar las defensas de este nodo.")

        elif action == "status":
            self.add_history("--- TOPOLOGÍA Y ESTADO DE LA RED ---")
            for nid, n in self.nodes.items():
                self.add_history(f"[{nid}] {n['name']} -> {n['status']}")

        else:
            self.add_history(f"Comando desconocido: '{action}'. Escribe 'help' para ver la guía.")

        if len(self.terminal_history) > 120:
            self.terminal_history = self.terminal_history[-120:]

    def render(self):
        draw_cyber_grid(self.screen, pygame.time.get_ticks())
        w = self.screen_width

        # 1. Cabecera
        draw_panel(self.screen, (24, 14, w - 48, 64), border_color=NEON_GREEN)
        t_txt = self.title_font.render("CYBERINFILTRATION // NETWORK HACKER SIMULATOR", True, NEON_GREEN)
        self.screen.blit(t_txt, (42, 22))
        sub_t = self.main_font.render("Control de Servidores & Terminal de Comandos SSH | Escribe 'help' o 'scan'", True, TEXT_WHITE)
        self.screen.blit(sub_t, (42, 50))

        # 2. Panel Superior: Topología de Red
        draw_panel(self.screen, (24, 86, w - 48, 205), border_color=CYAN, bg_color=(16, 20, 38))
        map_title = self.main_font.render("TOPOLOGÍA DE SERVIDORES Y FIREWALLS (Haz clic en un nodo para conectarte)", True, CYAN)
        self.screen.blit(map_title, (42, 96))

        # Líneas de conexión
        for nid, node in self.nodes.items():
            for target_id in node["connections"]:
                target_node = self.nodes[target_id]
                link_col = NEON_GREEN if node["status"] == "COMPROMISED" else (60, 75, 110)
                pygame.draw.line(self.screen, link_col, node["pos"], target_node["pos"], 3)

        # Nodos
        m_pos = pygame.mouse.get_pos()
        for nid, node in self.nodes.items():
            nx, ny = node["pos"]
            is_active = (nid == self.current_node_id)
            
            if node["status"] == "COMPROMISED":
                c_col = NEON_GREEN
                st_label = "COMPROMETIDO"
            elif node["status"] == "UNLOCKED":
                c_col = NEON_YELLOW
                st_label = "DISPONIBLE"
            else:
                c_col = (80, 85, 110)
                st_label = "BLOQUEADO"

            # Círculo del nodo
            pygame.draw.circle(self.screen, (20, 26, 48), (nx, ny), 25)
            pygame.draw.circle(self.screen, c_col, (nx, ny), 25, 3 if is_active else 2)

            if is_active:
                pygame.draw.circle(self.screen, CYAN, (nx, ny), 31, 2)

            # Etiqueta
            lbl = self.small_font.render(nid, True, TEXT_WHITE if is_active else TEXT_MUTED)
            self.screen.blit(lbl, (nx - 24, ny + 30))

        # 3. Terminal SSH Interactiva
        draw_panel(self.screen, (24, 300, w - 48, 360), border_color=NEON_GREEN, bg_color=(10, 14, 26))
        term_title = self.main_font.render("TERMINAL SSH INTERACTIVA - Escribe tus comandos y presiona ENTER", True, NEON_GREEN)
        self.screen.blit(term_title, (42, 310))

        # Mostrar últimas 10 líneas
        vis_lines = self.terminal_history[-10:]
        term_y = 342
        for line in vis_lines:
            if line.startswith(">>>") or line.startswith("¡") or line.startswith("=="):
                col = NEON_GREEN
            elif line.startswith(">"):
                col = CYAN
            elif "Error" in line or "DENEGADO" in line:
                col = RED_ALERT
            elif "Pista" in line or "Uso:" in line:
                col = NEON_YELLOW
            else:
                col = TEXT_WHITE

            l_surf = self.code_font.render(line, True, col)
            self.screen.blit(l_surf, (42, term_y))
            term_y += 24

        # Línea de input activo
        prompt_txt = "CIPHER@ROOTNET:~$ " + self.input_cmd
        prompt_surf = self.code_font.render(prompt_txt, True, NEON_YELLOW)
        self.screen.blit(prompt_surf, (42, 624))

        # Cursor
        if (pygame.time.get_ticks() // 350) % 2 == 0:
            cx = 42 + self.code_font.size(prompt_txt)[0]
            pygame.draw.rect(self.screen, NEON_GREEN, (cx, 624, 10, 18))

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
                    elif event.key == pygame.K_RETURN:
                        self.process_command(self.input_cmd)
                        self.input_cmd = ""
                    elif event.key == pygame.K_BACKSPACE:
                        self.input_cmd = self.input_cmd[:-1]
                    elif event.unicode and event.unicode.isprintable():
                        self.input_cmd += event.unicode

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    m_pos = pygame.mouse.get_pos()
                    for nid, node in self.nodes.items():
                        nx, ny = node["pos"]
                        dist = ((m_pos[0] - nx)**2 + (m_pos[1] - ny)**2)**0.5
                        if dist <= 28:
                            self.process_command(f"connect {nid}")
                            break

            self.render()

        if self.owns_display:
            pygame.quit()

if __name__ == "__main__":
    game = CyberHackerGame()
    game.run()
