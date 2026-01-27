try:
    password = input("Enter password: ")

    if len(password) < 6:
        raise ValueError("Password must be at least 6 characters long")

    print("Password accepted")

except ValueError as e:
    print("Error:", e)

    