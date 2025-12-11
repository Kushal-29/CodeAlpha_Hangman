# main.py
from words import get_random_word
from utils import display_hangman, get_masked_word

def valid_letter_input(s):
    """Return a single lowercase alphabetical letter, or None if invalid."""
    s = s.strip().lower()
    if len(s) == 1 and s.isalpha():
        return s
    return None

def play():
    secret_word = get_random_word()
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6

    print("Welcome to Hangman!")
    print("Guess the secret word letter by letter.")
    print(f"You are allowed {max_wrong} wrong guesses. Good luck!\n")

    while True:
        print(display_hangman(wrong_guesses))
        print("Word: ", get_masked_word(secret_word, guessed_letters))
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else '-'}")
        print(f"Wrong guesses left: {max_wrong - wrong_guesses}\n")

        user_input = input("Type a letter (or type 'quit' to exit): ").strip()
        if user_input.lower() == "quit":
            print("Thanks for playing. Bye!")
            return

        letter = valid_letter_input(user_input)
        if not letter:
            print("Please enter a single alphabetical letter (a-z).\n")
            continue

        if letter in guessed_letters:
            print(f"You already guessed '{letter}'. Try another letter.\n")
            continue

        guessed_letters.add(letter)

        if letter in secret_word:
            print(f"Good job! '{letter}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"Sorry, '{letter}' is NOT in the word.\n")

        # Check win
        if all(c in guessed_letters for c in secret_word):
            print(display_hangman(wrong_guesses))
            print("Word:", " ".join(secret_word))
            print("\n🎉 Congratulations — you guessed the word! You win! 🎉\n")
            break

        # Check lose
        if wrong_guesses >= max_wrong:
            print(display_hangman(wrong_guesses))
            print(f"\nYou ran out of guesses. The word was: '{secret_word}'. Better luck next time!\n")
            break

    # Ask to play again
    while True:
        again = input("Play again? (y/n): ").strip().lower()
        if again in ("y", "yes"):
            print("\n\n")
            play()
            return
        elif again in ("n", "no"):
            print("Thanks for playing. Bye!")
            return
        else:
            print("Please type 'y' or 'n'.")

if __name__ == "__main__":
    play()
