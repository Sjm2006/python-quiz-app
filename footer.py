# footer.py
#
# A reusable footer that can be added to any screen.
# Just call:  add_footer(parent)
# And it will stick to the bottom of the window.

import tkinter as tk
import config


def add_footer(parent):
    """
    Adds a footer bar at the bottom of the given window/frame.
    Shows the creator credit: Made by Soumyajeet
    """

    footer = tk.Frame(
        parent,
        bg="#0a0912",        # slightly darker than main background
        pady=6
    )
    footer.pack(side="bottom", fill="x")

    # Left side — a small decorative line
    tk.Frame(
        footer,
        bg=config.ACCENT,
        width=30,
        height=2
    ).pack(side="left", padx=(20, 8), pady=8)

    # Center — the credit text
    tk.Label(
        footer,
        text="✦  Made by  ",
        font=("Helvetica", 9),
        bg="#0a0912",
        fg=config.TEXT_GREY
    ).pack(side="left")

    # Name in accent color — stands out
    tk.Label(
        footer,
        text="Soumyajeet",
        font=("Georgia", 10, "bold"),
        bg="#0a0912",
        fg=config.ACCENT
    ).pack(side="left")

    # Right side — mirror decorative line
    tk.Frame(
        footer,
        bg=config.ACCENT,
        width=30,
        height=2
    ).pack(side="right", padx=(8, 20), pady=8)