# File Operations (Custom Module)


def file_menu():
    while True:
        print("\nFile Operations:")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            # Create an empty text file
            filename = input("Enter file name: ")
            file = open(filename, "w")
            file.close()
            print("File created successfully!")

        elif choice == "2":
            # Write data into a file
            filename = input("Enter file name: ")
            data = input("Enter data to write: ")

            file = open(filename, "w")
            file.write(data)
            file.close()
            print("Data written successfully!")

        elif choice == "3":
            # Read data from a file
            filename = input("Enter file name: ")
            file = open(filename, "r")
            print("File Content:")
            print(file.read())
            file.close()

        elif choice == "4":
            # Add data at the end of a file
            filename = input("Enter file name: ")
            data = input("Enter data to append: ")

            file = open(filename, "a")
            file.write("\n" + data)
            file.close()
            print("Data appended successfully!")

        elif choice == "5":
            break
        else:
            print("Invalid choice.")
