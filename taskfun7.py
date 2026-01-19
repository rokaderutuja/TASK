def countdown(n):
    if n == 0:          # base case
        print("Done!")
        return
    print(n)
    countdown(n - 1)    # recursive call

num = int(input("Enter a number: "))
countdown(num)
