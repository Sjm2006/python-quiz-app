# main.py
#
# ════════════════════════════════════════════════════════════
#  🧠 ULTIMATE QUIZ CHALLENGE
#  Run this file to start the app:  python main.py
# ════════════════════════════════════════════════════════════
#
# Project structure:
#
#   main.py             ← You are here. Run this to start.
#   questions.py        ← All quiz questions live here.
#   config.py           ← Colors, fonts, window settings.
#   quiz_logic.py       ← Score tracking, game state (no UI).
#   ui/
#     __init__.py       ← Makes "ui" a Python package.
#     app.py            ← Main window, switches between screens.
#     quiz_screen.py    ← The question + answer screen.
#     result_screen.py  ← The final score screen.

import sys
import os

# os.path.abspath gives the FULL path to this file,
# which fixes the "No module named ui" error on Windows
# when VS Code runs Python from a different directory.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import App


def main():
    """Create the app and run it."""
    app = App()
    app.run()


# This is the standard Python way to say:
# "Only run main() if this file is executed directly,
#  not if it's imported by something else."
if __name__ == "__main__":
    main()