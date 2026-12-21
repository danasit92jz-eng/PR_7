# Mathematical Operations
import math
def math_menu():
    # Display the mathematical menu
    while True:
        print("\nMathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            # Calculate factorial of a number
            number = int(input("Enter a number: "))
            print("Factorial:", math.factorial(number))

        elif choice == "2":
            # Calculate compound interest___ formula from ChatGPT
            principal = float(input("Enter principal amount: "))
            rate = float(input("Enter rate of interest (in %): "))
            years = float(input("Enter time (in years): "))

            amount = principal * (1 + rate / 100) ** years
            print("Compound Interest:", round(amount - principal, 2))

        elif choice == "3":
            # Calculate sine, cosine and tangent
            angle = float(input("Enter angle in degrees: "))
            radians = math.radians(angle)

            print("Sine:", round(math.sin(radians), 2))
            print("Cosine:", round(math.cos(radians), 2))
            print("Tangent:", round(math.tan(radians), 2))

        elif choice == "4":
            # Calculate area of a circle, rectangle or triangle
            print("1. Circle")
            print("2. Rectangle")
            print("3. Triangle")
            shape = input("Choose a shape: ")

            if shape == "1":
                radius = float(input("Enter radius: "))
                area = math.pi * radius * radius
                print("Area of Circle:", round(area, 2))

            elif shape == "2":
                length = float(input("Enter length: "))
                width = float(input("Enter width: "))
                print("Area of Rectangle:", length * width)

            elif shape == "3":
                base = float(input("Enter base: "))
                height = float(input("Enter height: "))
                print("Area of Triangle:", 0.5 * base * height)

            else:
                print("Invalid shape.")

        elif choice == "5":
            break

        else:
            print("Invalid choice.")
