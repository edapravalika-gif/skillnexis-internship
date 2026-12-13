import json
with open("student.json", "r") as file:
    data = json.load(file)
    print("Name:", data["name"])
    print("Age:", data["age"])
    print("Branch:", data["branch"])
    print("Skills:", data["skills"])
    print("Student Skills:")
    for skill in data["skills"]:
        print("-", skill)
print(data)
