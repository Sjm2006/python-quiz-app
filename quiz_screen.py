# ui/quiz_screen.py
#
# This file builds the main quiz screen — the part you see
# when answering questions. It knows nothing about scores
# or game rules; that's all handled by quiz_logic.py.
#
# Layout from top to bottom:
#   [Header bar: title + score + counter]
#   [Progress bar]
#   [Question card]
#   [4 Answer buttons]
#   [Feedback label]
#   [Next button]

import tkinter as tk
import config
from footer import add_footer


class QuizScreen:
    """
    Draws and manages the question-answering interface.

    Parameters:
        parent      - the root Tk window
        logic       - a QuizLogic instance (handles score etc.)
        on_finished - a function to call when the quiz is done
    """

    def __init__(self, parent, logic, on_finished):
        self.parent      = parent
        self.logic       = logic
        self.on_finished = on_finished

        self._build_header()
        self._build_progress_bar()
        self._build_question_card()
        self._build_answer_buttons()
        self._build_feedback_area()
        self._build_next_button()
        add_footer(self.parent)

        # Load the very first question
        self._load_question()

    # ── Building the layout ──────────────────────────────────

    def _build_header(self):
        """Top bar with the app title, question counter, and score."""
        header = tk.Frame(self.parent, bg=config.BG_CARD, pady=12)
        header.pack(fill="x")

        # App title on the left
        tk.Label(
            header,
            text="🧠 ULTIMATE QUIZ",
            font=config.FONT_TITLE,
            bg=config.BG_CARD,
            fg=config.ACCENT
        ).pack(side="left", padx=25)

        # Score on the right
        self.score_label = tk.Label(
            header,
            text="⭐ Score: 0",
            font=config.FONT_SCORE,
            bg=config.BG_CARD,
            fg=config.TEXT_GOLD
        )
        self.score_label.pack(side="right", padx=25)

        # Question counter, second from right
        self.counter_label = tk.Label(
            header,
            text="",
            font=config.FONT_COUNTER,
            bg=config.BG_CARD,
            fg=config.TEXT_GREY
        )
        self.counter_label.pack(side="right", padx=10)

    def _build_progress_bar(self):
        """A thin colored bar showing how far through the quiz we are."""
        frame = tk.Frame(self.parent, bg=config.BG_DARK, pady=5)
        frame.pack(fill="x", padx=config.PAD_X)

        self.progress_canvas = tk.Canvas(
            frame,
            height=8,
            bg="#2a2a4a",
            highlightthickness=0,
            bd=0
        )
        self.progress_canvas.pack(fill="x")

    def _build_question_card(self):
        """A card panel that shows the category badge and question text."""
        self.card = tk.Frame(
            self.parent,
            bg=config.BG_CARD,
            padx=30,
            pady=22
        )
        self.card.pack(fill="x", padx=config.PAD_X, pady=(10, 0))

        # Small colored badge showing category (e.g., "Q3 · Science")
        self.badge_label = tk.Label(
            self.card,
            text="",
            font=config.FONT_BADGE,
            bg=config.ACCENT,
            fg=config.TEXT_WHITE,
            padx=10,
            pady=3
        )
        self.badge_label.pack(anchor="w")

        # The actual question text
        self.question_label = tk.Label(
            self.card,
            text="",
            font=config.FONT_QUESTION,
            bg=config.BG_CARD,
            fg=config.TEXT_WHITE,
            wraplength=680,
            justify="left"
        )
        self.question_label.pack(anchor="w", pady=(10, 0))

    def _build_answer_buttons(self):
        """Four answer buttons labeled A, B, C, D."""
        answers_frame = tk.Frame(self.parent, bg=config.BG_DARK)
        answers_frame.pack(fill="x", padx=config.PAD_X, pady=config.PAD_Y)

        self.answer_buttons = []
        letters = ["A", "B", "C", "D"]

        for i in range(4):
            btn = tk.Button(
                answers_frame,
                text="",
                font=config.FONT_BUTTON,
                bg=config.BG_BUTTON,
                fg=config.TEXT_WHITE,
                activebackground=config.ACCENT,
                activeforeground=config.TEXT_WHITE,
                relief="flat",
                bd=0,
                padx=20,
                pady=11,
                cursor="hand2",
                anchor="w",
                command=lambda idx=i: self._on_answer_clicked(idx)
            )
            btn.pack(fill="x", pady=4)

            # Hover glow effect
            btn.bind("<Enter>", lambda e, b=btn: self._on_hover(b, True))
            btn.bind("<Leave>", lambda e, b=btn: self._on_hover(b, False))

            self.answer_buttons.append(btn)

    def _build_feedback_area(self):
        """Label that says 'Correct!' or 'Wrong! The answer was ...'"""
        self.feedback_label = tk.Label(
            self.parent,
            text="",
            font=config.FONT_FEEDBACK,
            bg=config.BG_DARK,
            fg=config.COLOR_CORRECT
        )
        self.feedback_label.pack(pady=4)

    def _build_next_button(self):
        """Button to move to the next question (disabled until answered)."""
        self.next_button = tk.Button(
            self.parent,
            text="NEXT QUESTION  →",
            font=config.FONT_NEXT_BTN,
            bg=config.ACCENT,
            fg=config.TEXT_WHITE,
            activebackground=config.ACCENT_HOVER,
            activeforeground=config.TEXT_WHITE,
            relief="flat",
            bd=0,
            padx=30,
            pady=12,
            cursor="hand2",
            state="disabled",
            command=self._on_next_clicked
        )
        self.next_button.pack(pady=(0, 15))

    # ── Loading a question ───────────────────────────────────

    def _load_question(self):
        """Fill the screen with the current question data."""
        q = self.logic.get_current_question()
        num   = self.logic.get_current_number()
        total = self.logic.get_total_questions()

        # Update the header counters
        self.counter_label.config(text=f"Question {num} / {total}")
        self.score_label.config(text=f"⭐ Score: {self.logic.get_score()}")

        # Update the question badge and text
        category = q.get("category", "")
        self.badge_label.config(text=f"Q{num}  ·  {category}")
        self.question_label.config(text=q["question"])

        # Fill in the four answer buttons
        letters = ["A", "B", "C", "D"]
        for i, btn in enumerate(self.answer_buttons):
            btn.config(
                text=f"  {letters[i]}.   {q['choices'][i]}",
                bg=config.BG_BUTTON,
                fg=config.TEXT_WHITE,
                state="normal"
            )

        # Clear feedback from the previous question
        self.feedback_label.config(text="")
        self.next_button.config(state="disabled", text="NEXT QUESTION  →")

        # Redraw the progress bar
        self._draw_progress_bar()

    def _draw_progress_bar(self):
        """Draw the filled portion of the progress bar."""
        self.parent.update_idletasks()
        width    = self.progress_canvas.winfo_width()
        fraction = self.logic.get_progress_fraction()
        filled   = int(fraction * width)

        self.progress_canvas.delete("all")
        if filled > 0:
            self.progress_canvas.create_rectangle(
                0, 0, filled, 8, fill=config.ACCENT, outline=""
            )

    # ── Event handlers ───────────────────────────────────────

    def _on_answer_clicked(self, button_index):
        """Called when the user clicks one of the A/B/C/D buttons."""
        q       = self.logic.get_current_question()
        chosen  = q["choices"][button_index]
        correct = q["answer"]

        is_correct = self.logic.submit_answer(chosen)

        if is_correct is None:
            return  # Already answered — do nothing

        # Disable all buttons so the user can't change their answer
        for btn in self.answer_buttons:
            btn.config(state="disabled")
            # Highlight the correct answer in green no matter what
            btn_choice = btn.cget("text").strip()[3:].strip()
            if btn_choice == correct:
                btn.config(bg=config.COLOR_CORRECT, fg=config.BG_DARK)

        clicked_btn = self.answer_buttons[button_index]

        if is_correct:
            self.feedback_label.config(
                text="✅  Correct!  Nice one! 🎉",
                fg=config.COLOR_CORRECT
            )
            self.score_label.config(text=f"⭐ Score: {self.logic.get_score()}")
            self._flash_score()
        else:
            # Paint the clicked wrong answer red
            clicked_btn.config(bg=config.COLOR_WRONG, fg=config.TEXT_WHITE)
            self.feedback_label.config(
                text=f"❌  Wrong!  The answer was:  {correct}",
                fg=config.COLOR_WRONG
            )

        # Update and show the Next button
        is_last = self.logic.is_last_question()
        self.next_button.config(
            state="normal",
            text="SEE RESULTS  🏆" if is_last else "NEXT QUESTION  →"
        )

    def _on_next_clicked(self):
        """Called when the user clicks 'Next Question'."""
        self.logic.advance()

        if self.logic.is_finished():
            self.on_finished()   # Tell the App to switch to ResultScreen
        else:
            self._load_question()

    def _on_hover(self, button, is_entering):
        """Light up a button when the mouse moves over it."""
        if button.cget("state") == "disabled":
            return  # Don't hover-highlight answered buttons
        if is_entering:
            button.config(bg="#252550")
        else:
            button.config(bg=config.BG_BUTTON)

    def _flash_score(self, count=5):
        """Make the score label flash gold when you get one right."""
        if count <= 0:
            self.score_label.config(fg=config.TEXT_GOLD)
            return
        color = config.TEXT_WHITE if count % 2 == 0 else config.TEXT_GOLD
        self.score_label.config(fg=color)
        self.parent.after(140, lambda: self._flash_score(count - 1))
