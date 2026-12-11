
import calculator

print("===== SIMPLE CALCULATOR =====")

while True:
    print("\nChoose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Thank you for using the calculator!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice! Try again.")
        continue

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        result = calculator.add(num1, num2)

    elif choice == "2":
        result = calculator.subtract(num1, num2)

    elif choice == "3":
        result = calculator.multiply(num1, num2)

    elif choice == "4":
        result = calculator.divide(num1, num2)

    print("Result:", result)
