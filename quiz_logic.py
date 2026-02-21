# quiz_logic.py
#
# This file is the "brain" of the quiz.
# It handles questions, scores, and game state —
# completely separate from any buttons or visuals.
#
# Keeping logic and UI apart is a good habit called
# "separation of concerns". It makes code easier to fix.

import random
from questions import QUESTIONS


class QuizLogic:
    """
    Manages all quiz state: which question we're on,
    the score, and whether we've answered yet.
    """

    def __init__(self):
        # Shuffle questions so the order is different each game
        self.questions = random.sample(QUESTIONS, len(QUESTIONS))
        self.current_index = 0
        self.score = 0
        self.answered = False   # Prevents double-clicking an answer

    # ── Getters (read info about the current state) ──────────

    def get_current_question(self):
        """Returns the full question dictionary for the current question."""
        return self.questions[self.current_index]

    def get_current_number(self):
        """Returns the question number (1-based, so humans see '1' not '0')."""
        return self.current_index + 1

    def get_total_questions(self):
        """How many questions are in this quiz?"""
        return len(self.questions)

    def get_score(self):
        """Current score."""
        return self.score

    def get_progress_fraction(self):
        """Returns a number from 0.0 to 1.0 showing how far along we are."""
        return self.current_index / self.get_total_questions()

    def get_percentage(self):
        """Score as a percentage (0–100)."""
        return int((self.score / self.get_total_questions()) * 100)

    def is_last_question(self):
        """True if we're on the very last question."""
        return self.current_index == self.get_total_questions() - 1

    def is_finished(self):
        """True if all questions have been answered and we've moved past them."""
        return self.current_index >= self.get_total_questions()

    # ── Actions (change state) ────────────────────────────────

    def submit_answer(self, chosen_text):
        """
        Check if the chosen answer is correct.
        Returns True if correct, False if not.
        Also updates the score.
        """
        if self.answered:
            return None  # Already answered — ignore extra clicks

        self.answered = True
        correct = self.get_current_question()["answer"]
        is_correct = (chosen_text == correct)

        if is_correct:
            self.score += 1

        return is_correct

    def advance(self):
        """Move to the next question and reset the answered flag."""
        self.current_index += 1
        self.answered = False

    def restart(self):
        """Reset everything to start a brand new game."""
        self.__init__()

    # ── Result helpers ────────────────────────────────────────

    def get_result_info(self):
        """
        Based on the final score percentage, return a
        tuple of (emoji, message, color_name) for the results screen.
        """
        pct = self.get_percentage()

        if pct == 100:
            return ("🏆", "PERFECT SCORE!", "gold")
        elif pct >= 80:
            return ("🎉", "Excellent Work!", "correct")
        elif pct >= 60:
            return ("👍", "Good Job!", "accent")
        elif pct >= 40:
            return ("📚", "Keep Practicing!", "grey")
        else:
            return ("💪", "Don't Give Up!", "wrong")
