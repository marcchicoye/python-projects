"""Project name: one sentence on what the program does."""
import random

def main() -> None:
    words = [
        'rainbow', 'computer', 'science',
        'programming', 'python', 'mathematics',
        'player', 'condition', 'reverse',
        'water', 'board', 'geeks'
    ]
    word = random.choice(words)

    name = input("What is your name? ")
    print("Good Luck ! ", name)

    print("Guess the characters")

    for i in range(len(word)):
        print("_", end="")
    print()

    attemps = 12
    guesses = ""

    while attemps > 0:
        character = input("Guess a character: ")
        guesses += character

        if character in word:
            for c in word:
                if c in guesses:
                    print(c, end="")
                else:
                    print("_", end="")
            print()
        else:
            print("Wrong")
            attemps -= 1

        if len(guesses) == len(word):
            break

    if attemps > 0:
        print("You win")
    else:
        print("You lose")

    print(f"The word is: {word}")



if __name__ == "__main__":
    main()
