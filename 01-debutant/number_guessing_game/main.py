"""Nom du projet : une phrase sur ce que fait le programme.

"""
import random
import string

def main() -> None:
    low = 1
    high = 100
    print(f"Welcome in the game of guessing a number between {low} and {high}")
    computer_chosen_number = random.randint(low, high)
    attempt = 7

    while attempt > 0:

        user_guessed_number = get_number_from_user(low, high)
        result = analyse_number(user_guessed_number, computer_chosen_number)
        print(result)

        if "good" in result:
            break

        attempt -= 1

    if attempt == 0:
        print("Better change next time")

def get_number_from_user(low, high) -> int:
    is_correct_number = False
    input_number = 0
    while not is_correct_number:
        try:
            input_number = int(input("guess the number: "))
            if not (low <= input_number and input_number <= high):
                print(f"Choose a number between {low} and {high}")
                is_correct_number = False
            else:
                is_correct_number = True
        except ValueError:
            print("Please choose a number!")
    return input_number

def analyse_number(number_to_analyse, computer_chosen_number) -> string:
    result = ""
    if number_to_analyse > computer_chosen_number:
        result = "Too High"
    elif number_to_analyse < computer_chosen_number:
        result = "Too Low"
    else:
        result = "Wow, good guess!"

    return result








if __name__ == "__main__":
    main()
