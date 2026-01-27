try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    op = input("Enter operation (+, -, *, /): ")

    if op == "+":
        print("Result:", num1 + num2)

    elif op == "-":
        print("Result:", num1 - num2)

    elif op == "*":
        print("Result:", num1 * num2)

    elif op == "/":
        if num2 == 0:
            raise ZeroDivisionError
        print("Result:", num1 / num2)

    else:
        print("Invalid operation!")

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
