
def calculator():
    print("\n================================")
    print("       SIMPLE CALCULATOR")
    print("================================")

    while True:
        try:
            # Taking input from user
            num1 = float(input("\nEnter first number: "))
            num2 = float(input("Enter second number: "))

            # Displaying operations
            print("\nChoose an operation:")
            print("1. Addition (+)")
            print("2. Subtraction (-)")
            print("3. Multiplication (*)")
            print("4. Division (/)")

            choice = input("\nEnter your choice (1-4): ")

            # Performing calculation
            if choice == "1":
                result = num1 + num2
                operation = "Addition"

            elif choice == "2":
                result = num1 - num2
                operation = "Subtraction"

            elif choice == "3":
                result = num1 * num2
                operation = "Multiplication"

            elif choice == "4":
                if num2 == 0:
                    print("\nError! Cannot divide by zero.")
                    continue

                result = num1 / num2
                operation = "Division"

            else:
                print("\nInvalid operation! Please choose 1-4.")
                continue

            # Displaying result
            print("\n================================")
            print("Operation:", operation)
            print("First Number:", num1)
            print("Second Number:", num2)
            print("Result:", result)
            print("================================")

            # Asking user to continue
            again = input("\nDo you want to calculate again? (yes/no): ")

            if again.lower() not in ["yes", "y"]:
                break

        except ValueError:
            print("\nInvalid input! Please enter valid numbers.")

    print("\nThank you for using the calculator!")


calculator()
