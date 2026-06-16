import json

students = [
    {"name":"aman","age":23,"city":"Delhi","course":"MBA","marks":85},
    {"name":"badal","age":19,"city":"Mumbai","course":"BSc","marks":68},
    {"name":"abhishek","age":21,"city":"Pune","course":"BTech","marks":75},
    {"name":"aditya","age":20,"city":"Chennai","course":"BCom","marks":90}
]

with open("students.json", "w") as f:
    json.dump(students, f, indent=4)

with open("students.json", "r") as f:
    data = json.load(f)

for student in data:
    if student["marks"] > 70:
        print(student)

print("Total number of students =", len(data))