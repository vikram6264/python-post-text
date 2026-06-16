import json



students = [
    {
        "name": "vikram",
        "age": 20,
        "city": "Bhopal",
        "course": "Python",
        "marks": 85
    },

    {
        "name": "amit",
        "age": 21,
        "city": "Indore",
        "course": "Java",
        "marks": 65
    },

    {
        "name": "om",
        "age": 22,
        "city": "Delhi",
        "course": "C++",
        "marks": 78
    },

    {
        "name": "abhi",
        "age": 20,
        "city": "Pune",
        "course": "Data Science",
        "marks": 92
    }
]



with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("Data saved successfully")



with open("students.json", "r") as file:
    data = json.load(file)

print("\nStudents with marks > 70")

for student in data:
    if student["marks"] > 70:
        print(student["name"], "-", student["marks"])

print("\nTotal students:", len(data))