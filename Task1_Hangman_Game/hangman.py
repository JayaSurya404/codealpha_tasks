import random

words = ["python", "apple", "computer", "gaming", "internship"]

word = random.choice(words)

guessed = []
chances = 6

print("===== HANGMAN GAME =====")

while chances > 0:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print("You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.append(guess)

    if guess not in word:
        chances -= 1
        print("Wrong Guess!")
        print("Remaining Chances:", chances)

if chances == 0:
    print("Game Over!")
    print("Word was:", word)