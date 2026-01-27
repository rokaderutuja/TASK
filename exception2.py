try:
    age = int(input("Enter your age: "))

    if age <= 0:
        raise ValueError("Age must be a positive number")

    print("Your age is:", age)

except ValueError:
    print("Invalid input! Please enter a valid age.")
