# Datetime and Time Operations module

import datetime
import time

def datetime_menu():
    # Display the datetime menu
    while True:
        print("\n*****Datetime and Time Operations:*****")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Current Date and Time:", datetime.datetime.now())
        elif choice == "2":
            # Calculate difference 
            date1 = input("Enter the first date (YYYY-MM-DD): ")
            date2 = input("Enter the second date (YYYY-MM-DD): ")
            d1 = datetime.datetime.strptime(date1, "%Y-%m-%d")
            d2 = datetime.datetime.strptime(date2, "%Y-%m-%d")
            difference = abs(d2 - d1)
            print("Difference:", difference.days, "days")
        elif choice == "3":
            # Display date in a custom format
            today = datetime.datetime.now()
            print("Formatted Date:", today.strftime("%d-%m-%Y"))
        elif choice == "4":
            # Simple stopwatch
            input("Press Enter to start the stopwatch...")
            start = time.time()
            input("Press Enter to stop the stopwatch...")
            end = time.time()
            print("Time:", round(end - start, 2), "seconds")

        elif choice == "5":
            # Simple countdown timer
            seconds = int(input("Enter time in seconds: "))
            while seconds > 0:
                print(seconds)
                time.sleep(1) #no idea about time space so___ help from chat gpt 
                seconds = seconds - 1
            print("Time is up!")
        elif choice == "6":
            break
        else:
            print("Invalid choice.")
