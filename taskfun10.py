def total_marks(*marks):
    return sum(marks)

n = int(input("Enter number of subjects: "))
marks = []

for i in range(n):
    m = int(input(f"Enter marks for subject {i+1}: "))
    marks.append(m)

print("Total Marks:", total_marks(*marks))
