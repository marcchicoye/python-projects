"""Project name: one sentence on what the program does."""
import random
import words as words

def mask_unguessed_char(word_to_guess, guessed_characters):
    word_to_display = []
    for c in word_to_guess:
        if c in guessed_characters:
            word_to_display.append(c)
        else:
            word_to_display.append('-')
    return " ".join(word_to_display)

def analyze_word(character, word, guessed_characters, wrong_guesses):
    is_char_in_word = True
    if character in word:
        if character not in guessed_characters:
            guessed_characters += character
    else:
        wrong_guesses.add(character)
        is_char_in_word = False

    return wrong_guesses, guessed_characters, is_char_in_word


def main() -> None:

    word = random.choice(words.words)
    attempts = 12
    guesses = ""
    wrong_guesses = set()

    name = input("What is your name? ")
    print("Good Luck ! ", name)

    print("\nGuess the characters")

    while attempts > 0:
        print(mask_unguessed_char(word, guesses))

        character = input("Guess a character: ")

        while len(character) != 1:
            character = input("Please type only one character: ")

        character = character.lower()

        wrong_guesses, guesses, is_char_in_word = analyze_word(character, word, guesses, wrong_guesses)

        if not is_char_in_word:
            print("Wrong")
            attempts -= 1


        print(f"You have {attempts} more guesses")

        if len(guesses) == len(set(word)):
            break

    ending_message = "You win" if attempts > 0 else "You lose"
    print(ending_message)

    print(f"The word is: {word}")



if __name__ == "__main__":
    main()
