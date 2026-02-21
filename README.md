# 🧠 Ultimate Quiz Challenge

> A beautiful desktop quiz game built with **Python** and **Tkinter** — fetches fresh questions from the internet every time you play!

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)
![Made by](https://img.shields.io/badge/Made%20by-Soumyajeet-red?style=flat-square)

---

## 📸 Preview

```
┌─────────────────────────────────────────────────────┐
│  🧠 ULTIMATE QUIZ              Question 3 / 10  ⭐ 2 │
│▓▓▓▓▓▓▓▓▓░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│                                                     │
│  Q3 · Science                                       │
│  Which gas do plants absorb from the air?           │
│                                                     │
│  [ A.  Oxygen          ]                            │
│  [ B.  Carbon Dioxide  ] ✅                         │
│  [ C.  Nitrogen        ]                            │
│  [ D.  Hydrogen        ]                            │
│                                                     │
│  ✅ Correct! Nice one! 🎉                           │
│              [ NEXT QUESTION → ]                    │
│─────────────────────────────────────────────────────│
│   ▬▬▬   ✦  Made by  Soumyajeet   ▬▬▬              │
└─────────────────────────────────────────────────────┘
```

---

## ✨ Features

- 🌐 **Live Questions** — Fetches random questions from the internet using the [Open Trivia Database](https://opentdb.com) API — no two games are the same
- 🎨 **Beautiful Dark UI** — Custom dark theme with smooth animations and hover effects
- 📊 **Score Tracking** — Tracks your score in real time with a flashing gold counter
- 📈 **Progress Bar** — Visual bar showing how far through the quiz you are
- ✅ **Instant Feedback** — Green for correct, red for wrong, always shows the right answer
- 🏆 **Results Screen** — Final score with percentage, star rating, and performance message
- 📡 **Offline Fallback** — If there's no internet, built-in questions are used automatically
- 🔄 **Play Again** — Fetches a completely fresh set of questions every time you restart

---

## 🗂️ Project Structure

```
Quiz app Using Python/
│
├── main.py              ← Entry point — run this to start the app
├── questions.py         ← Fetches questions from the API
├── config.py            ← All colors, fonts, and window settings
├── quiz_logic.py        ← Game rules, score tracking (no UI code)
├── footer.py            ← Reusable footer widget
│
├── app.py               ← Main window, switches between screens
├── quiz_screen.py       ← The question and answer screen
├── result_screen.py     ← The final score screen
│
├── .gitignore           ← Files Git should ignore
└── README.md            ← You are reading this!
```

---

## 🚀 How to Run

### Requirements
- Python 3.x — download from [python.org](https://www.python.org/downloads/)
- No extra libraries needed — everything used is built into Python!

### Steps

**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/quiz-app-python.git
```

**2. Go into the project folder**
```bash
cd quiz-app-python
```

**3. Run the app**
```bash
python main.py
```

The window will open automatically. Make sure you have an internet connection for live questions!

---

## ⚙️ Customisation

You can easily change quiz settings by editing the top of `questions.py`:

```python
TOTAL_QUESTIONS = 10      # How many questions per game (max 50)

DIFFICULTY = "medium"     # "easy"  |  "medium"  |  "hard"  |  "any"

CATEGORY = "any"          # "any" for mixed, or pick a number:
                          #   9  = General Knowledge
                          #  17  = Science & Nature
                          #  22  = Geography
                          #  23  = History
                          #  18  = Computers
                          #  21  = Sports
                          #  11  = Film
                          #  12  = Music
```

No other files need to be touched — just change these 3 lines and run again!

---

## 🧠 How It Works

```
main.py  →  app.py  →  quiz_screen.py   (shows questions)
                    →  result_screen.py  (shows final score)

All screens read from:
    config.py      (colors and fonts)
    quiz_logic.py  (score and game state)
    questions.py   (fetches questions from API)
```

1. `main.py` starts the app
2. `app.py` shows a loading screen and fetches questions from the internet
3. `quiz_screen.py` displays each question with 4 answer buttons
4. When you answer, `quiz_logic.py` checks if it's correct and updates the score
5. After all questions, `result_screen.py` shows your final score
6. Clicking Play Again fetches a brand new set of questions

---

## 📡 API Used

This app uses the **[Open Trivia Database](https://opentdb.com)** — a free, open-source quiz API.

- ✅ Completely free
- ✅ No account or API key required
- ✅ Over 4,000 questions across 24 categories
- ✅ Questions available in Easy, Medium, and Hard difficulty

Example API call the app makes:
```
https://opentdb.com/api.php?amount=10&difficulty=medium&type=multiple
```

---

## 📁 File Explanations

| File | Purpose |
|---|---|
| `main.py` | The entry point. Run this file to start everything |
| `questions.py` | Calls the API and returns questions in the right format |
| `config.py` | Every color, font, and size setting in one place |
| `quiz_logic.py` | Pure game logic — score, current question, win conditions |
| `app.py` | Creates the window and switches between quiz and results |
| `quiz_screen.py` | Builds the question UI, handles button clicks |
| `result_screen.py` | Builds the final score screen |
| `footer.py` | Reusable footer widget added to every screen |

---

## 🐛 Troubleshooting

**`ModuleNotFoundError: No module named 'ui'`**
> Make sure you run the app from inside the project folder using `python main.py`, not by clicking the file directly.

**Questions not loading / app stuck on loading screen**
> Check your internet connection. The app will automatically fall back to built-in questions if the API is unreachable.

**`python` command not found**
> Try `python3 main.py` instead. On Windows you can also try `py main.py`.

**Window doesn't open**
> Make sure tkinter is available. It comes with Python by default, but on some Linux systems you may need to run: `sudo apt-get install python3-tk`

---


---

## 👨‍💻 Made By

**Soumyajeet**

If you found this project helpful, consider giving it a ⭐ on GitHub!

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

> Questions are provided by [Open Trivia Database](https://opentdb.com) under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.