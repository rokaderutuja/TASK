try:
    username = input("Enter username: ")

    if username == "":
        raise ValueError("Username cannot be empty")

    if len(username) < 4:
        raise ValueError("Username must be at least 4 characters long")

    if " " in username:
        raise ValueError("Username must not contain spaces")

    print("Valid username:", username)

except ValueError as error:
    print("Error:", error)
    