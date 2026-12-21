# Random Data Generation

import random
import string


def random_menu():
    # Display the random data menu
    while True:
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Random Sampling from Dataset")
        print("6. Simple Game Simulation")
        print("7. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Random Number:", random.randint(1, 100))

        elif choice == "2":
            numbers = []
            for i in range(5):
                numbers.append(random.randint(1, 100))
            print("Random List:", numbers)

        elif choice == "3":
            # Generate a random password_____ help from Chatgpt
            password = ""
            length = int(input("Enter password length: "))
            for i in range(length):
                number = random.randint(1, 9)
                password = password + str(number)
            print("Generated Password:", password)

        elif choice == "4":
            # Generate a 6-digit OTP
            otp = random.randint(100000, 999999)
            print("Generated OTP:", otp)

        elif choice == "5":
            # Select random items from a sample dataset
            dataset = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
            print("Dataset:", dataset)
            print("Random Sample:", random.sample(dataset, 3))

        elif choice == "6":
            # Simple number guessing game
            number = random.randint(1, 10)
            guess = int(input("Guess a number between 1 and 10: "))
            if guess == number:
                print("You win!")
            else:
                print("You lose. Number was:", number)

        elif choice == "7":
            break
        else:
            print("Invalid choice.")
