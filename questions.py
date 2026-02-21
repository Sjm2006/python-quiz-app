# questions.py
#
# Instead of hardcoding questions, this file FETCHES them
# from the internet using a free API called:
#   Open Trivia Database → https://opentdb.com
#
# No account needed. No API key needed. Completely free.
#
# It returns questions like:
#   "What is the capital of France?"
#   with 4 choices and the correct answer
#
# We use Python's built-in "urllib" — no pip install needed!

import urllib.request   # for making internet requests
import urllib.parse     # for building URLs
import json             # for reading the API response
import html             # for cleaning special characters like &amp;


# ── Settings you can change ──────────────────────────────────

TOTAL_QUESTIONS = 10      # How many questions to fetch (max 50)

DIFFICULTY = "medium"     # Options: "easy"  "medium"  "hard"  "any"

CATEGORY = "any"          # Pick a category number, or "any" for mixed
                          #
                          # Category options:
                          #   "any"  = mixed topics (recommended)
                          #   9      = General Knowledge
                          #   10     = Books
                          #   11     = Film
                          #   12     = Music
                          #   14     = Television
                          #   15     = Video Games
                          #   17     = Science & Nature
                          #   18     = Computers
                          #   19     = Mathematics
                          #   20     = Mythology
                          #   21     = Sports
                          #   22     = Geography
                          #   23     = History
                          #   27     = Animals
                          #   28     = Vehicles


# ── Fallback questions (used if internet is not available) ───

FALLBACK_QUESTIONS = [
    {
        "question": "What is the capital of France?",
        "choices":  ["Berlin", "Madrid", "Paris", "Rome"],
        "answer":   "Paris",
        "category": "Geography"
    },
    {
        "question": "Which planet is closest to the Sun?",
        "choices":  ["Venus", "Mercury", "Earth", "Mars"],
        "answer":   "Mercury",
        "category": "Science"
    },
    {
        "question": "How many sides does a hexagon have?",
        "choices":  ["5", "7", "8", "6"],
        "answer":   "6",
        "category": "Math"
    },
    {
        "question": "What is 12 × 12?",
        "choices":  ["124", "144", "132", "148"],
        "answer":   "144",
        "category": "Math"
    },
    {
        "question": "Who wrote Romeo and Juliet?",
        "choices":  ["Charles Dickens", "Mark Twain", "William Shakespeare", "Jane Austen"],
        "answer":   "William Shakespeare",
        "category": "Literature"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "choices":  ["Atlantic", "Indian", "Arctic", "Pacific"],
        "answer":   "Pacific",
        "category": "Geography"
    },
    {
        "question": "Which animal is the fastest on land?",
        "choices":  ["Lion", "Horse", "Cheetah", "Leopard"],
        "answer":   "Cheetah",
        "category": "Nature"
    },
    {
        "question": "How many colors are in a rainbow?",
        "choices":  ["5", "8", "6", "7"],
        "answer":   "7",
        "category": "Science"
    },
    {
        "question": "What year did World War II end?",
        "choices":  ["1943", "1944", "1945", "1946"],
        "answer":   "1945",
        "category": "History"
    },
    {
        "question": "What is the hardest natural substance on Earth?",
        "choices":  ["Gold", "Iron", "Diamond", "Quartz"],
        "answer":   "Diamond",
        "category": "Science"
    },
]


# ── The main function that fetches questions ─────────────────

def fetch_questions():
    """
    Calls the Open Trivia Database API and returns a list
    of question dictionaries in the same format our app expects.

    If the internet is unavailable or the API fails,
    it quietly falls back to the built-in questions.
    """

    print("🌐 Fetching questions from the internet...")

    # Build the API URL
    url = _build_api_url()

    try:
        # Make the request (10 second timeout so app doesn't hang)
        with urllib.request.urlopen(url, timeout=10) as response:
            raw_data = response.read().decode("utf-8")

        # Parse the JSON response
        data = json.loads(raw_data)

        # response_code 0 means success
        if data["response_code"] != 0:
            print("⚠️  API returned no results. Using built-in questions.")
            return FALLBACK_QUESTIONS

        # Convert the API format into our app's format
        questions = _parse_api_response(data["results"])

        print(f"✅ Fetched {len(questions)} questions successfully!")
        return questions

    except Exception as error:
        # This catches: no internet, timeout, bad response, anything
        print(f"⚠️  Could not fetch questions ({error})")
        print("📚 Using built-in questions instead.")
        return FALLBACK_QUESTIONS


def _build_api_url():
    """
    Builds the URL to call the API with our settings.

    Example URL:
    https://opentdb.com/api.php?amount=10&difficulty=medium&type=multiple
    """

    # Start with the required parameters
    params = {
        "amount": TOTAL_QUESTIONS,
        "type":   "multiple",    # Always use multiple choice (4 options)
    }

    # Only add difficulty if it's not "any"
    if DIFFICULTY != "any":
        params["difficulty"] = DIFFICULTY

    # Only add category if it's not "any"
    if CATEGORY != "any":
        params["category"] = CATEGORY

    base_url = "https://opentdb.com/api.php"
    query    = urllib.parse.urlencode(params)
    full_url = f"{base_url}?{query}"

    print(f"   URL: {full_url}")
    return full_url


def _parse_api_response(api_results):
    """
    Converts the raw API data into the format our app uses.

    The API gives us:
        {
            "question":          "What color is the sky?",
            "correct_answer":    "Blue",
            "incorrect_answers": ["Red", "Green", "Yellow"],
            "category":          "General Knowledge"
        }

    We need:
        {
            "question": "What color is the sky?",
            "choices":  ["Blue", "Red", "Green", "Yellow"],  ← shuffled
            "answer":   "Blue",
            "category": "General Knowledge"
        }
    """
    import random

    questions = []

    for item in api_results:

        # The API uses HTML encoding like &amp; &quot; &#039;
        # html.unescape() converts them back to normal characters
        question_text   = html.unescape(item["question"])
        correct_answer  = html.unescape(item["correct_answer"])
        wrong_answers   = [html.unescape(a) for a in item["incorrect_answers"]]
        category        = html.unescape(item["category"])

        # Mix the correct answer in with the wrong ones and shuffle
        all_choices = wrong_answers + [correct_answer]
        random.shuffle(all_choices)

        questions.append({
            "question": question_text,
            "choices":  all_choices,
            "answer":   correct_answer,
            "category": category
        })

    return questions


# ── This is what the rest of the app imports ─────────────────
# quiz_logic.py does:  from questions import QUESTIONS
# So we define QUESTIONS here by calling fetch_questions()
# This runs once when the app starts up.

QUESTIONS = fetch_questions()