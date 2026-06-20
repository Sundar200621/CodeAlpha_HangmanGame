import random

WORDS = ["python", "hangman", "computer", "keyboard", "program"]
MAX_INCORRECT = 6


def choose_word():
    return random.choice(WORDS)


def display_word(word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def play_hangman():
    word = choose_word()
    guessed_letters = []
    incorrect_guesses = 0

    print("Welcome to Hangman!")
    print(f"You have {MAX_INCORRECT} incorrect guesses allowed.\n")

    while incorrect_guesses < MAX_INCORRECT:
        print(f"Word: {display_word(word, guessed_letters)}")
        print(f"Incorrect guesses: {incorrect_guesses}/{MAX_INCORRECT}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!\n")
            if all(letter in guessed_letters for letter in word):
                print(f"Congratulations! You guessed the word: {word}")
                return
        else:
            incorrect_guesses += 1
            print(f"Wrong! '{guess}' is not in the word.\n")

    print(f"Game over! You ran out of guesses. The word was: {word}")


if __name__ == "__main__":
    play_hangman()
