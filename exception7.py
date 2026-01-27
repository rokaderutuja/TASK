class UsernameNotFoundError(Exception):
    pass


def login(username):
    users = ["admin", "rutuja", "user123"]  # existing users

    if username not in users:
        raise UsernameNotFoundError("Username not found")

    print("Login successful!")


# main program
try:
    uname = input("Enter username: ")
    login(uname)

except UsernameNotFoundError as e:
    print("Login failed:", e)
