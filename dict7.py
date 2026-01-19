#use loop
personal_info = {
    "name": "Rutuja",
    "city": "Mumbai",
    "skills": ["Python", "C", "Cpp"],
    "email": "rutuja@gmail.com"
}

for key, value in personal_info.items():
    print(key, ":", value)
