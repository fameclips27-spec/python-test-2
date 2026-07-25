def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

try:
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Choose (1-4): ")
    num = float(input("First Number: "))
    num1 = float(input("Second Number: "))

    if choice == "1":
        print(add(num, num1))
    elif choice == "2":
        print(subtract(num, num1))
    elif choice == "3":
        print(multiply(num, num1))
    elif choice == "4":
        print(divide(num, num1))
    else:
        print("Invalid choice")

except ValueError:
    print("Enter Numbers Only!")

except ZeroDivisionError:
    print("Can't divide by zero.")
    
