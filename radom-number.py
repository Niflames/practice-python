import random

secret_number = random.randint(1, 10)


while True:
    guess = input("Guess the number (between 1 and 10): ")


    if guess.isdigit():
        guess = int(guess)
        if guess == secret_number:
            print("Congratulations! You guessed the correct number:", secret_number)
            break
        elif guess < secret_number:
            print("Try higher!")
        else:
            print("Try lower!")
    else:
        print("Invalid input. Please enter a valid number between 1 and 10.")



