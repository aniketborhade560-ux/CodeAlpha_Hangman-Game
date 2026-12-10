import random

WORDS = ["python", "coding", "laptop", "internet", "program"]
MAX_WRONG = 6


def play():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0

    print("=== HANGMAN ===")
    print(f"You have {MAX_WRONG} wrong guesses allowed.\n")

    while wrong < MAX_WRONG:
        display = " ".join(c if c in guessed else "_" for c in word)
        print(f"Word: {display}")
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")
        print(f"Guessed so far: {', '.join(guessed) if guessed else 'none'}")

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue
        if guess in guessed:
            print("You already guessed that.\n")
            continue

        guessed.append(guess)

        if guess in word:
            print("Correct!\n")
        else:
            wrong += 1
            print("Wrong!\n")

        if all(c in guessed for c in word):
            print(f"You won! The word was '{word}'.")
            return

    print(f"Game over! The word was '{word}'.")


if __name__ == "__main__":
    play()

