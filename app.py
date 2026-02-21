# app.py
#
# The main application shell.
# Creates the window, shows a loading screen while questions
# are being fetched from the internet, then switches between
# the quiz screen and results screen.

import tkinter as tk
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import config


class App:
    """
    The main application class.
    Manages the window and switches between screens.
    """

    def __init__(self):
        # Create the main window first
        self.root = tk.Tk()
        self.root.title(config.WINDOW_TITLE)
        self.root.geometry(f"{config.WINDOW_WIDTH}x{config.WINDOW_HEIGHT}")
        self.root.resizable(False, False)
        self.root.configure(bg=config.BG_DARK)
        self._center_window()

        # Show a loading screen immediately
        self._show_loading_screen()

        # After 100ms, fetch questions and start the quiz
        # (the 100ms delay lets the loading screen actually appear first)
        self.root.after(100, self._load_questions_and_start)

    def _center_window(self):
        """Put the window in the middle of the screen."""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth()  - config.WINDOW_WIDTH)  // 2
        y = (self.root.winfo_screenheight() - config.WINDOW_HEIGHT) // 2
        self.root.geometry(f"{config.WINDOW_WIDTH}x{config.WINDOW_HEIGHT}+{x}+{y}")

    def _clear_screen(self):
        """Destroy all widgets currently on screen."""
        for widget in self.root.winfo_children():
            widget.destroy()

    # ── Loading screen ───────────────────────────────────────

    def _show_loading_screen(self):
        """Show a simple loading message while questions are being fetched."""
        self._clear_screen()

        frame = tk.Frame(self.root, bg=config.BG_DARK)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text="🧠",
            font=("", 60),
            bg=config.BG_DARK
        ).pack(pady=(80, 10))

        tk.Label(
            frame,
            text="ULTIMATE QUIZ",
            font=config.FONT_TITLE,
            bg=config.BG_DARK,
            fg=config.ACCENT
        ).pack()

        tk.Label(
            frame,
            text="Fetching fresh questions from the internet...",
            font=config.FONT_COUNTER,
            bg=config.BG_DARK,
            fg=config.TEXT_GREY
        ).pack(pady=(30, 5))

        # Animated dots label
        self.loading_label = tk.Label(
            frame,
            text="Please wait ●",
            font=config.FONT_FEEDBACK,
            bg=config.BG_DARK,
            fg=config.ACCENT
        )
        self.loading_label.pack()

        # Start the dot animation
        self._animate_loading(0)

        # Force the window to actually draw before we start fetching
        self.root.update()

    def _animate_loading(self, step):
        """Cycle through dots to show the app is working."""
        dots = ["Please wait ●", "Please wait ● ●", "Please wait ● ● ●"]
        if hasattr(self, "loading_label"):
            try:
                self.loading_label.config(text=dots[step % 3])
                self.root.after(400, lambda: self._animate_loading(step + 1))
            except Exception:
                pass  # Loading screen was replaced — stop animating

    def _load_questions_and_start(self):
        """
        Import questions (this triggers the API fetch),
        create the QuizLogic, then show the quiz screen.
        """
        # Importing here (not at the top) means the fetch happens
        # AFTER the loading screen is already visible
        from quiz_logic import QuizLogic
        from quiz_screen import QuizScreen
        from result_screen import ResultScreen

        # Store these for use in show_quiz / show_results
        self._QuizScreen    = QuizScreen
        self._ResultScreen  = ResultScreen
        self._QuizLogic     = QuizLogic

        # Create quiz logic (this uses the fetched questions)
        self.logic = QuizLogic()

        # Now show the actual quiz
        self.show_quiz()

    # ── Screen switching ─────────────────────────────────────

    def show_quiz(self):
        """Switch to the quiz question screen."""
        self._clear_screen()
        self.current_screen = self._QuizScreen(
            parent      = self.root,
            logic       = self.logic,
            on_finished = self.show_results
        )

    def show_results(self):
        """Switch to the final results screen."""
        self._clear_screen()
        self.current_screen = self._ResultScreen(
            parent      = self.root,
            logic       = self.logic,
            on_restart  = self.restart_quiz
        )

    def restart_quiz(self):
        """
        Fetch brand new questions and restart the quiz.
        This gives a completely fresh set of questions every time!
        """
        # Show loading screen again
        self._show_loading_screen()
        # Reload questions after a short delay
        self.root.after(100, self._reload_and_restart)

    def _reload_and_restart(self):
        """Force questions.py to re-fetch from the API."""
        # Re-import questions module to get fresh questions
        import importlib
        import questions
        importlib.reload(questions)

        from quiz_logic import QuizLogic
        import importlib as il
        import quiz_logic as ql
        il.reload(ql)

        self.logic = ql.QuizLogic()
        self.show_quiz()

    def run(self):
        """Start the tkinter event loop — keeps the window open."""
        self.root.mainloop()