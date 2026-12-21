# Main file of Multi-Utility Toolkit
#folder name(packeg) is toolkit
from toolkit import datetime_module
from toolkit import math_module
from toolkit import random_module
from toolkit import uuid_module
from toolkit import file_module

def main_menu():
    # main menu
    while True:
        print("\n******************************")
        print("Welcome to Multi-Utility Toolkit")
        print("******************************")
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            datetime_module.datetime_menu()
        elif choice == "2":
            math_module.math_menu()
        elif choice == "3":
            random_module.random_menu()
        elif choice == "4":
            uuid_module.generate_uuid()
        elif choice == "5":
            file_module.file_menu()
        elif choice == "6":
            # Explore the attributes of a module
            module_name = input("Enter module name to explore (math/random/time/uuid): ")

            if module_name == "math":
                print("Available Attributes in math module:")
                print(dir(math_module.math))
            elif module_name == "random":
                print("Available Attributes in random module:")
                print(dir(random_module.random))
            elif module_name == "time":
                print("Available Attributes in time module:")
                print(dir(datetime_module.time))
            elif module_name == "uuid":
                print("Available Attributes in uuid module:")
                print(dir(uuid_module.uuid))
            else:
                print("Module not found.")

        elif choice == "7":
            #Exit the program
            print("==============================")
            print("**********Thank you********")
            print("==============================")
            break
        else:
            print("Invalid choice. Please try again.")

#Run the main menu 
main_menu()
