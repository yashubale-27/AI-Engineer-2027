students = {}
students["name"] = input("Enter name: ")
students["age"] = int(input("Enter age: "))
students["Roll Number"] = input("Enter roll number: ")
students["Course"] = input("Enter course: ")
students["College"] = input("Enter college: ")
students["City"] = input("Enter city: ")
print("=" * 30)
print("       STUDENT PROFILE")
print("=" * 30)

for key, value in students.items():
    print(f"{key:<10}: {value}")

print("=" * 30)