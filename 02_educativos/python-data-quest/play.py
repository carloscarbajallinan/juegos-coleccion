import sys
import argparse
from pathlib import Path

# Añadir ruta al sys.path
root_dir = Path(__file__).resolve().parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

def main():
    parser = argparse.ArgumentParser(description="Python Data Quest - The MCDN Chronicles")
    parser.add_argument("--gui", action="store_true", help="Iniciar en modo gráfico (CustomTkinter)")
    parser.add_argument("--terminal", action="store_true", help="Iniciar en consola interactiva")
    args = parser.parse_args()

    if args.gui:
        from data_quest.ui.gui_view import main as run_gui
        run_gui()
    elif args.terminal:
        from data_quest.ui.terminal_view import TerminalView
        TerminalView().main_menu()
    else:
        print("\n=======================================================")
        print("     🚀 BIENVENIDO A PYTHON DATA QUEST (MCDN) 🚀")
        print("=======================================================")
        print("Selecciona cómo deseas jugar:")
        print("  [1] Modo Gráfico Moderno (CustomTkinter IDE)")
        print("  [2] Modo Terminal Ciberpunk (Consola interactiva)")
        print("  [Q] Salir")
        choice = input("\nOpción (1/2/Q) [Default: 1] > ").strip().upper()

        if choice == "2":
            from data_quest.ui.terminal_view import TerminalView
            TerminalView().main_menu()
        elif choice == "Q":
            sys.exit(0)
        else:
            try:
                from data_quest.ui.gui_view import main as run_gui
                run_gui()
            except Exception as e:
                print(f"\nNo se pudo iniciar la interfaz gráfica ({e}).")
                print("Iniciando en modo Terminal interactivo...\n")
                from data_quest.ui.terminal_view import TerminalView
                TerminalView().main_menu()

if __name__ == "__main__":
    main()
