# config.py
#
# All visual settings are kept here in one place.
# Change colors, fonts, and sizes here — it updates
# everywhere in the app automatically.

# ── Window settings ─────────────────────────────────────────
WINDOW_TITLE  = "🧠 Ultimate Quiz Challenge"
WINDOW_WIDTH  = 780
WINDOW_HEIGHT = 600

# ── Color palette ────────────────────────────────────────────
# Think of these like paint colors you pick before painting a room.

BG_DARK       = "#0f0e17"   # Main background — deep dark navy
BG_CARD       = "#1a1a2e"   # Card/panel background — slightly lighter
BG_BUTTON     = "#16213e"   # Answer button background

ACCENT        = "#e94560"   # Main brand color — hot red/pink
ACCENT_HOVER  = "#ff6b8a"   # Lighter version for mouse hover

COLOR_CORRECT = "#00d9a3"   # Bright teal-green for correct answers
COLOR_WRONG   = "#ff4757"   # Bright red for wrong answers

TEXT_WHITE    = "#fffffe"   # Main text (almost white)
TEXT_GREY     = "#a7a9be"   # Dimmed / secondary text
TEXT_GOLD     = "#ffd700"   # Gold color for score display

# ── Fonts ────────────────────────────────────────────────────
# Each tuple is (font_name, size, style)

FONT_TITLE    = ("Georgia",       22, "bold")
FONT_QUESTION = ("Georgia",       16, "normal")
FONT_BUTTON   = ("Helvetica",     12, "normal")
FONT_SCORE    = ("Courier New",   14, "bold")
FONT_COUNTER  = ("Courier New",   11, "normal")
FONT_BADGE    = ("Courier New",   11, "bold")
FONT_FEEDBACK = ("Helvetica",     13, "bold")
FONT_NEXT_BTN = ("Helvetica",     13, "bold")
FONT_RESULT_H = ("Georgia",       28, "bold")
FONT_RESULT_S = ("Courier New",   48, "bold")
FONT_RESULT_P = ("Helvetica",     16, "normal")

# ── Spacing ──────────────────────────────────────────────────
PAD_X = 25   # Horizontal padding around main content
PAD_Y = 12   # Vertical padding between sections
