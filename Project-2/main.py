import random

def get_hint(number, guess):
    if guess < number:
        return "The guess of the number that you have entered is too low"
    elif guess > number:
        return "The guess of the number that you have entered is too high"
    return "Correct!"

def even_or_odd(number):
    return "This is an even number" if number % 2 == 0 else "This is an odd number"

def play_game():
    name = input("May I ask you for your name?\n")
    print(f"{name}, we are going to play a game. I am thinking of a number between 1 and 100")
    number = random.randint(1, 100)
    print(even_or_odd(number))
    print("Go ahead. Guess!")

    max_chances = 6
    attempts = 0

    while attempts < max_chances:
        try:
            guess = int(input("Guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        attempts += 1
        if guess == number:
            print(f"Congratulations! You guessed correctly.")
            break
        else:
            print(get_hint(number, guess))
            print("Try Again!")
    else:  # runs after 6 unsuccessful attempts
        print(f"Nope. The number I was thinking of was {number}")

    again = input("Do you want to play again? (y/n)\n")
    if again.lower() == "y":
        play_game()

play_game()
