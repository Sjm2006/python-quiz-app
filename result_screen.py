# ui/result_screen.py
#
# This file draws the final results screen.
# It shows your score, a percentage, a star rating,
# and two buttons: "Play Again" and "Exit".
#
# It receives the logic object to read the final score from,
# and a callback function to call if the user wants to play again.

import tkinter as tk
import config
from footer import add_footer


class ResultScreen:
    """
    Shows the final score and lets the user restart or quit.

    Parameters:
        parent     - the root Tk window
        logic      - a QuizLogic instance (to read final score)
        on_restart - function to call when 'Play Again' is clicked
    """

    def __init__(self, parent, logic, on_restart):
        self.parent     = parent
        self.logic      = logic
        self.on_restart = on_restart

        self._build_screen()

    def _build_screen(self):
        """Build the full results screen layout."""

        score   = self.logic.get_score()
        total   = self.logic.get_total_questions()
        pct     = self.logic.get_percentage()

        # Get the emoji/message/color based on the score
        emoji, message, color_name = self.logic.get_result_info()

        # Map color names from logic.py to actual hex colors from config.py
        color_map = {
            "gold"   : config.TEXT_GOLD,
            "correct": config.COLOR_CORRECT,
            "accent" : config.ACCENT,
            "grey"   : config.TEXT_GREY,
            "wrong"  : config.COLOR_WRONG,
        }
        result_color = color_map.get(color_name, config.TEXT_WHITE)

        # Outer frame fills the whole window
        outer = tk.Frame(self.parent, bg=config.BG_DARK)
        outer.pack(fill="both", expand=True)

        # Big result emoji
        tk.Label(
            outer,
            text=emoji,
            font=("", 62),
            bg=config.BG_DARK
        ).pack(pady=(45, 5))

        # Result headline ("PERFECT SCORE!", "Good Job!", etc.)
        tk.Label(
            outer,
            text=message,
            font=config.FONT_RESULT_H,
            bg=config.BG_DARK,
            fg=result_color
        ).pack()

        # Score card (the white number box in the middle)
        self._build_score_card(outer, score, total, pct)

        # Star rating row
        self._build_star_rating(outer, score, total)

        # Play Again / Exit buttons
        self._build_buttons(outer)

    def _build_score_card(self, parent, score, total, pct):
        """The panel that shows the big number score."""
        card = tk.Frame(parent, bg=config.BG_CARD, padx=50, pady=22)
        card.pack(pady=20)

        # Big score number like "8 / 10"
        tk.Label(
            card,
            text=f"{score}  /  {total}",
            font=config.FONT_RESULT_S,
            bg=config.BG_CARD,
            fg=config.TEXT_GOLD
        ).pack()

        # Percentage line
        tk.Label(
            card,
            text=f"You scored  {pct}%",
            font=config.FONT_RESULT_P,
            bg=config.BG_CARD,
            fg=config.TEXT_GREY
        ).pack(pady=(4, 0))

    def _build_star_rating(self, parent, score, total):
        """Show filled and empty stars based on the score."""
        # Work out how many filled stars out of 5
        filled = round((score / total) * 5)
        empty  = 5 - filled
        stars  = "⭐" * filled + "☆" * empty

        tk.Label(
            parent,
            text=stars,
            font=("", 24),
            bg=config.BG_DARK
        ).pack(pady=5)

    def _build_buttons(self, parent):
        """Play Again and Exit buttons side by side."""
        btn_row = tk.Frame(parent, bg=config.BG_DARK)
        btn_row.pack(pady=18)

        # Play Again button
        tk.Button(
            btn_row,
            text="🔄  Play Again",
            font=config.FONT_NEXT_BTN,
            bg=config.ACCENT,
            fg=config.TEXT_WHITE,
            activebackground=config.ACCENT_HOVER,
            activeforeground=config.TEXT_WHITE,
            relief="flat",
            bd=0,
            padx=28,
            pady=12,
            cursor="hand2",
            command=self.on_restart
        ).pack(side="left", padx=12)

        # Exit button
        tk.Button(
            btn_row,
            text="Exit  ✕",
            font=config.FONT_NEXT_BTN,
            bg=config.BG_BUTTON,
            fg=config.TEXT_GREY,
            activebackground="#2a2a4a",
            activeforeground=config.TEXT_WHITE,
            relief="flat",
            bd=0,
            padx=28,
            pady=12,
            cursor="hand2",
            command=self.parent.destroy
        ).pack(side="left", padx=12)
