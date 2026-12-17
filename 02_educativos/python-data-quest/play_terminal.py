import sys
from pathlib import Path

# Asegurar path
root_dir = Path(__file__).resolve().parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

from data_quest.ui.terminal_view import TerminalView

def main():
    view = TerminalView()
    view.main_menu()

if __name__ == "__main__":
    main()
