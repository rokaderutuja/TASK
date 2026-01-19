def sum_and_average(numbers):
    total = sum(numbers)
    avg = total / len(numbers)
    return total, avg
n = int(input("How many numbers? "))
numbers = []