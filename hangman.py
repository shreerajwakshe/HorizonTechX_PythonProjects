import random

words = ["python", "laptop", "keyboard", "program", "college"]
word = random.choice(words)
guessed = []
wrong = 0

print("Hangman Game")
print("You have 6 chances")

while wrong < 6:
    display = ""
    for letter in word:
        if letter in guessed:
            display = display + letter + " "
        else:
            display = display + "_ "
    print(display)

    if "_" not in display:
        print("You won!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1:
        print("Please enter only one letter")
    elif guess in guessed:
        print("You already guessed this")
    elif guess in word:
        guessed.append(guess)
        print("Correct!")
    else:
        guessed.append(guess)
        wrong = wrong + 1
        print("Wrong! Chances left:", 6 - wrong)

if wrong == 6:
    print("You lost! The word was", word)
