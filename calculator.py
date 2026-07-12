# Smart Digital Calculator using Python

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

def percentage(a, b):
    return (a * b) / 100

def power(a, b):
    return a ** b


while True:
    print("\n===== Smart Digital Calculator =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Percentage")
    print("6. Power")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "7":
        print("Calculator Closed")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        print("Result =", add(num1, num2))

    elif choice == "2":
        print("Result =", subtract(num1, num2))

    elif choice == "3":
        print("Result =", multiply(num1, num2))

    elif choice == "4":
        print("Result =", divide(num1, num2))

    elif choice == "5":
        print("Result =", percentage(num1, num2), "%")

    elif choice == "6":
        print("Result =", power(num1, num2))

    else:
        print("Invalid Choice!")