import os
import sys
import time
from pathlib import Path
from data_quest.engine.models import PlayerProfile, Challenge, World, ValidationResult
from data_quest.engine.code_validator import CodeValidator
from data_quest.engine.state_manager import StateManager
from data_quest.worlds.registry import WorldRegistry

# Colores ANSI
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"
BLUE = "\033[94m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"

class TerminalView:
    """Interfaz de consola interactiva con estética Sci-Fi / Data Engineer."""

    def __init__(self):
        self.profile = StateManager.load_profile()

    def clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def print_banner(self):
        print(f"{CYAN}{BOLD}")
        print("  ╔══════════════════════════════════════════════════════════════════════╗")
        print("  ║           PYTHON DATA QUEST: THE MCDN CHRONICLES                     ║")
        print("  ║      Aprende Python y Ciencia de Datos Jugando y Escribiendo Código  ║")
        print("  ╚══════════════════════════════════════════════════════════════════════╝")
        print(f"{RESET}")

    def show_profile_hud(self):
        xp_next = self.profile.level * 250
        pct = min(100, int((self.profile.xp / xp_next) * 100)) if xp_next > 0 else 100
        bar_len = 20
        filled = int((pct / 100) * bar_len)
        bar = f"{GREEN}{'█' * filled}{DIM}{'░' * (bar_len - filled)}{RESET}"

        print(f"{BOLD}👤 Operador:{RESET} {YELLOW}{self.profile.name}{RESET} | "
              f"{BOLD}Nivel:{RESET} {CYAN}{self.profile.level}{RESET} | "
              f"{BOLD}XP:{RESET} {self.profile.xp}/{xp_next} [{bar}] {pct}% | "
              f"{BOLD}Retos Superados:{RESET} {GREEN}{len(self.profile.completed_challenges)}{RESET}")
        print("─" * 74)

    def main_menu(self):
        while True:
            self.clear()
            self.print_banner()
            self.show_profile_hud()

            print(f"\n{BOLD}SECTORES DE LA ESTACIÓN (MUNDOS DISPONIBLES):{RESET}\n")
            worlds = WorldRegistry.get_all_worlds()
            for w in worlds:
                unlocked = w.number in self.profile.unlocked_worlds
                status_icon = f"{GREEN}🔓 ACTIVO{RESET}" if unlocked else f"{RED}🔒 BLOQUEADO{RESET}"
                boss_tag = f" {MAGENTA}[BOSS DISPONIBLE]{RESET}" if w.number <= 2 else ""
                print(f"  [{CYAN}{w.number}{RESET}] Mundo {w.number}: {BOLD}{w.title}{RESET} ({w.week_mapped.split(':')[0]}) - {status_icon}{boss_tag}")

            print(f"\n  [{YELLOW}S{RESET}] Editar / Ejecutar archivo externo 'solucion.py'")
            print(f"  [{YELLOW}R{RESET}] Reiniciar progreso de jugador")
            print(f"  [{RED}Q{RESET}] Salir de la terminal")

            opt = input(f"\n{BOLD}Selecciona un mundo o comando > {RESET}").strip().upper()

            if opt == "Q":
                print(f"\n{CYAN}¡Sesión finalizada! Tus datos han sido guardados en el núcleo. ¡Hasta la próxima, Carlos!{RESET}\n")
                break
            elif opt == "R":
                confirm = input("¿Estás seguro de reiniciar tu progreso? (S/N): ").strip().upper()
                if confirm == "S":
                    self.profile = PlayerProfile()
                    StateManager.save_profile(self.profile)
                    print(f"{YELLOW}Progreso reiniciado.{RESET}")
                    time.sleep(1)
            elif opt == "S":
                self.run_external_solution_file()
            elif opt.isdigit():
                w_num = int(opt)
                if w_num in self.profile.unlocked_worlds:
                    self.explore_world(w_num)
                else:
                    print(f"{RED}⚠️ Este sector está bloqueado. Completa el mundo anterior para desbloquearlo.{RESET}")
                    time.sleep(1.5)

    def explore_world(self, world_number: int):
        world = WorldRegistry.get_world(world_number)
        if not world:
            return

        while True:
            self.clear()
            self.print_banner()
            self.show_profile_hud()

            print(f"{MAGENTA}{BOLD}═══ MUNDO {world.number}: {world.title.upper()} ═══{RESET}")
            print(f"{DIM}{world.week_mapped}{RESET}\n")
            print(f"{world.lore}\n")
            print(f"{BOLD}RETOS Y DESAFÍOS DEL SECTOR:{RESET}")

            for i, ch in enumerate(world.challenges, 1):
                completed = self.profile.is_challenge_completed(ch.challenge_id)
                tag = f"{GREEN}✔ SUPERADO{RESET}" if completed else f"{YELLOW}⚪ PENDIENTE{RESET}"
                boss_marker = f"{RED}[BOSS FIGHT] {RESET}" if ch.is_boss else ""
                print(f"  [{CYAN}{i}{RESET}] {boss_marker}{BOLD}{ch.title}{RESET} ({ch.xp_reward} XP) - {tag}")

            print(f"\n  [{YELLOW}V{RESET}] Volver al mapa de mundos")
            opt = input(f"\n{BOLD}Elige un desafío para ingresar > {RESET}").strip().upper()

            if opt == "V":
                break
            elif opt.isdigit():
                idx = int(opt) - 1
                if 0 <= idx < len(world.challenges):
                    self.play_challenge(world, world.challenges[idx])

    def play_challenge(self, world: World, challenge: Challenge):
        while True:
            self.clear()
            self.print_banner()
            self.show_profile_hud()

            boss_hdr = f"{RED}🔥 BOSS FIGHT 🔥\n{RESET}" if challenge.is_boss else ""
            print(f"{boss_hdr}{CYAN}{BOLD}══ {challenge.title.upper()} ══{RESET}")
            print(f"{BOLD}🎯 Objetivo:{RESET} {challenge.objective}\n")
            print(f"{BOLD}🏢 Analogía de Negocio:{RESET} {challenge.business_analogy}\n")
            print(f"{RED}{BOLD}⚠️ La Trampa Común (Gotcha Alert):{RESET} {YELLOW}{challenge.gotcha_alert}{RESET}\n")

            print(f"{BOLD}CÓDIGO BASE SUGERIDO:{RESET}")
            print("┌" + "─" * 68 + "┐")
            for line in challenge.starter_code.strip().split("\n"):
                print(f"│ {line:<66} │")
            print("└" + "─" * 68 + "┘")

            print(f"\n{BOLD}ACCIONES:{RESET}")
            print(f"  [{CYAN}1{RESET}] Escribir / Pegar código en la consola")
            print(f"  [{CYAN}2{RESET}] Cargar y evaluar archivo local 'solucion.py'")
            print(f"  [{CYAN}3{RESET}] Consultar pistas ({len(challenge.hints)} disponibles)")
            print(f"  [{YELLOW}V{RESET}] Volver al sector")

            choice = input(f"\n{BOLD}Selecciona acción > {RESET}").strip().upper()

            if choice == "V":
                break
            elif choice == "3":
                print(f"\n{MAGENTA}{BOLD}💡 PISTAS PEDAGÓGICAS:{RESET}")
                for idx, hint in enumerate(challenge.hints, 1):
                    print(f"  {idx}. {hint}")
                input(f"\n{DIM}Presiona Enter para continuar...{RESET}")
            elif choice == "2":
                self.evaluate_solution_file(world, challenge)
            elif choice == "1":
                self.input_code_interactive(world, challenge)

    def input_code_interactive(self, world: World, challenge: Challenge):
        print(f"\n{CYAN}{BOLD}MODO INSERCIÓN DE CÓDIGO:{RESET}")
        print(f"{DIM}Escribe o pega tu código Python abajo.")
        print("Para enviar tu código a evaluación, escribe ':run' en una línea vacía.")
        print(f"Para cancelar, escribe ':cancel'.{RESET}\n")

        lines = []
        while True:
            try:
                line = input()
            except (EOFError, KeyboardInterrupt):
                break
            if line.strip() == ":run":
                break
            elif line.strip() == ":cancel":
                return
            lines.append(line)

        user_code = "\n".join(lines)
        self.process_code_evaluation(world, challenge, user_code)

    def evaluate_solution_file(self, world: World, challenge: Challenge):
        sol_path = Path("solucion.py")
        if not sol_path.exists():
            # Crear archivo plantilla si no existe
            sol_path.write_text(challenge.starter_code, encoding="utf-8")
            print(f"\n{YELLOW}Se ha generado el archivo 'solucion.py' con la plantilla base.")
            print(f"Ábrelo con tu editor favorito (VS Code, Notepad, etc.), escribe tu solución y guárdalo.")
            print(f"Luego presiona Enter aquí para evaluarlo.{RESET}")
            input(f"\n{DIM}Presiona Enter cuando lo hayas guardado...{RESET}")

        try:
            user_code = sol_path.read_text(encoding="utf-8")
            self.process_code_evaluation(world, challenge, user_code)
        except Exception as e:
            print(f"{RED}Error al leer 'solucion.py': {e}{RESET}")
            input(f"\n{DIM}Presiona Enter para continuar...{RESET}")

    def run_external_solution_file(self):
        print(f"\n{CYAN}Inspeccionando 'solucion.py'...{RESET}")
        sol_path = Path("solucion.py")
        if not sol_path.exists():
            print(f"{RED}No se encontró el archivo 'solucion.py' en la raíz.{RESET}")
        else:
            code = sol_path.read_text(encoding="utf-8")
            print(f"{GREEN}Archivo cargado con éxito ({len(code.splitlines())} líneas).{RESET}")
        input(f"\n{DIM}Presiona Enter para continuar...{RESET}")

    def process_code_evaluation(self, world: World, challenge: Challenge, user_code: str):
        print(f"\n{CYAN}⚡ [EVALUANDO EN SANDBOX DETERMINISTA]...{RESET}\n")
        time.sleep(0.4)

        result: ValidationResult = CodeValidator.evaluate(challenge, user_code)

        if result.stdout_output:
            print(f"{DIM}─── Salida estándar generada por tu código ───{RESET}")
            print(f"{result.stdout_output.rstrip()}")
            print(f"{DIM}──────────────────────────────────────────────{RESET}\n")

        if result.success:
            print(f"{GREEN}{BOLD}{result.feedback}{RESET}\n")
            if not self.profile.is_challenge_completed(challenge.challenge_id):
                self.profile.mark_challenge_completed(challenge.challenge_id)
                leveled_up = self.profile.add_xp(result.xp_earned)
                print(f"{YELLOW}⭐ +{result.xp_earned} XP ganados!{RESET}")
                if leveled_up:
                    print(f"{MAGENTA}{BOLD}🎉 ¡SUBISTE DE NIVEL! Ahora eres Nivel {self.profile.level}.{RESET}")

                # Si es el boss del mundo, desbloquear el siguiente mundo
                if challenge.is_boss:
                    next_world = world.number + 1
                    if next_world not in self.profile.unlocked_worlds:
                        self.profile.unlocked_worlds.append(next_world)
                        print(f"{GREEN}{BOLD}🔓 ¡NUEVO MUNDO DESBLOQUEADO: MUNDO {next_world}!{RESET}")

                StateManager.save_profile(self.profile)
            else:
                print(f"{DIM}(Ya habías superado este reto previamente. Tu código sigue siendo válido.){RESET}")
        else:
            print(f"{RED}{BOLD}{result.feedback}{RESET}\n")
            if result.gotcha_triggered:
                print(f"{YELLOW}{BOLD}⚠️ ALERTA DE TRAMPA COMÚN:{RESET} {result.gotcha_triggered}\n")

        input(f"\n{DIM}Presiona Enter para volver...{RESET}")
