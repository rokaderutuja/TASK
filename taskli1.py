subjects = ["Maths", "Science", "English", "History", "Geography"]

for subject in subjects:
    print(subject)
    #OR add the subject in the middle by insert ()
    subjects = ["Maths", "Science", "English", "History", "Geography"]

subjects.insert(2,"computer")
for subject in subjects:
    print(subject)
    
    #Remove the subject by remove ()
    subjects = ["Maths", "Science", "English", "History", "Geography"]

subjects.remove("History")
for subject in subjects:
    print(subject)
    
    #Sort the list alphabetically
    subjects = ["Math", "Science", "English", "History", "Geography"]

subjects.sort()

print(subjects)

    
    