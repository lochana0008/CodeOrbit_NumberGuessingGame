import random

# This function starts the number guessing game
def guessing_game():

    # Generate a random number between 1 and 100
    number = random.randint(1, 100)

    # Store the number of attempts
    attempts = 0

    print("\nI have selected a number between 1 and 100.")
    print("Try to guess it!")

    while True:

        try:
            # Take the user's guess
            guess = int(input("Enter your guess: "))

            # Increase the attempt count
            attempts += 1

        
            # Give a hint based on the guess
            if guess > number:
                print("Too high! Try again.")

            elif guess < number:
                print("Too low! Try again.")

            else:
                print("Congratulations! You guessed the number.")
                print("Number of attempts:", attempts)
                break

        except ValueError:
            print("Invalid input. Please enter a number.")


# Loop to allow the user to play multiple rounds
while True:

    guessing_game()

    # Ask the user if they want to play again
    play_again = input("\nDo you want to play again? (yes/no): ")

    if play_again.lower() == "no":
        print("Thanks for playing!")
        break

    elif play_again.lower() != "yes":
        print("Invalid input. Exiting the game.")
        break
