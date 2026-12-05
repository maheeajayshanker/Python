# Create
student = {
    "name": "mahee",
    "age": 20,
    "course": "Python"
}

# Read
print(student["name"])
print(student.get("age"))

# Update
student["age"] = 21
student["city"] = "Delhi"

# Delete
del student["course"]

print(student)
