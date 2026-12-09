import random

# List of 5 predefined words
words = ["python", "computer", "apple", "school", "coding"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
wrong_guesses = 0

print("===== WELCOME TO HANGMAN =====")

# Main game loop
while wrong_guesses < max_attempts:

    display_word = ""

    # Display guessed letters and blanks
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:", max_attempts - wrong_guesses)

    # Check winning condition
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        print("The word was:", secret_word)
        break

    # Take letter input
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

# Losing condition
if wrong_guesses == max_attempts:
    print("\nGame Over! You lost.")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")