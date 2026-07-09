import random
from words import words
from Hangman_art import stages


def play_game():
    word = random.choice(words)
    display = ["_"] * len(word)

    guessed_letters = []
    lives = 6

    print("\n" + "=" * 40)
    print("          HANGMAN GAME")
    print("=" * 40)
    print("Guess the hidden word!")
    print("You have 6 lives.\n")

    while lives > 0 and "_" in display:

        print(stages[lives])
        print("Word :", " ".join(display))
        print("Lives:", "❤ " * lives)

        if guessed_letters:
            print("Guessed Letters:", ", ".join(guessed_letters))

        guess = input("\nGuess a letter: ").lower()

        # Input Validation
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter only one alphabet.")
            continue

        # Already Guessed
        if guess in guessed_letters:
            print("⚠️ You already guessed this letter.")
            continue

        guessed_letters.append(guess)

        # Correct Guess
        if guess in word:

            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess

            print("✅ Correct Guess!")

        # Wrong Guess
        else:
            lives -= 1
            print("❌ Wrong Guess!")

    # Win
    if "_" not in display:
        print("\n" + "=" * 40)
        print("🎉 CONGRATULATIONS!")
        print("You guessed the word:", word.upper())
        print("=" * 40)

    # Lose
    else:
        print(stages[0])
        print("\n" + "=" * 40)
        print("💀 GAME OVER!")
        print("Correct word was:", word.upper())
        print("=" * 40)


# Main Program
while True:

    play_game()

    choice = input("\nDo you want to play again? (y/n): ").lower()

    if choice != "y":
        print("\nThanks for playing ❤️")
        break