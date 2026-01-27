def accept_positive_number():
    while True:
        try:
            num = float(input("Enter a positive number: "))
            if num <= 0:
                raise ValueError
            return num
        except ValueError:
            print("Please enter a valid positive number.")
