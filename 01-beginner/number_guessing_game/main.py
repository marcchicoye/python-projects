"""Guess a number

The computer will choose a number between 1 and 100
The user has 7 attempts to guess the number
"""
import random

def main() -> None:
    low = 1
    high = 100
    print(f"Welcome to the game of guessing a number between {low} and {high}")
    computer_chosen_number = random.randint(low, high)
    attempt = 7

    while attempt > 0:

        user_guessed_number = get_number_from_user(low, high)
        result = analyse_number(user_guessed_number, computer_chosen_number)
        print(result)

        if user_guessed_number == computer_chosen_number:
            break

        attempt -= 1

    if attempt == 0:
        print("Better luck next time")
        print(f"The computer chose {computer_chosen_number}")

def get_number_from_user(low, high) -> int:
    while True:
        try:
            input_number = int(input("guess the number: "))
            if not (low <= input_number <= high):
                print(f"Choose a number between {low} and {high}")
            else:
                return input_number
        except ValueError:
            print("Please choose a number!")

def analyse_number(number_to_analyse, computer_chosen_number) -> str:
    if number_to_analyse > computer_chosen_number:
        return "Too High"
    elif number_to_analyse < computer_chosen_number:
        return "Too Low"
    else:
        return "Wow, good guess!"


if __name__ == "__main__":
    main()
