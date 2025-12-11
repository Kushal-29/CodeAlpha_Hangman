# words.py
import random

WORDS = [
    "python",
    "hangman",
    "developer",
    "learning",
    "computer"
]

def get_random_word():
    """Return a random word from the WORDS list."""
    return random.choice(WORDS).lower()
