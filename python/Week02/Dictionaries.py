students = {}
students["name"] = input("Enter name: ")
students["age"] = int(input("Enter age: "))
students["City"] = input("Enter city: ")
students["Course"] = input("Enter course: ")
print("=" * 30)
print("       STUDENT DETAILS")
print("=" * 30)

for key, value in students.items():
    print(f"{key:<10}: {value}")

print("=" * 30)

students["age"] = 21
print(f"Updated age: {students['age']}")