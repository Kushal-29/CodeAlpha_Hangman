# utils.py

HANGMAN_PICS = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========="""
]

def display_hangman(wrong_guesses):
    """Return the ascii hangman for the number of wrong guesses (0-6)."""
    if wrong_guesses < 0:
        wrong_guesses = 0
    if wrong_guesses >= len(HANGMAN_PICS):
        wrong_guesses = len(HANGMAN_PICS) - 1
    return HANGMAN_PICS[wrong_guesses]

def get_masked_word(secret_word, guessed_letters):
    """Return the secret_word masked with underscores for unguessed letters."""
    return " ".join([c if c in guessed_letters else "_" for c in secret_word])
