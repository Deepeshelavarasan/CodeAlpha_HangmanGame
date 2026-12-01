import random

words = ["python", "apple", "computer", "orange", "program"]

word = random.choice(words)

guessed = []
wrong = 0
max_wrong = 6

print("WELCOME TO HANGMAN GAME!")

while wrong < max_wrong:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if all(letter in guessed for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter!")
        continue

    if guess in guessed:
        print("You already guessed that letter!")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        wrong += 1
        print("Wrong guess!")
        print("Remaining chances:", max_wrong - wrong)

else:
    print("\nGAME OVER!")
    print("The correct word was:", word)