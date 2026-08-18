student = ("Yash", 20, "Male", "B.Tech")
Name , Age , Gender , Course = student
print(f"Name : {Name}")
print(f"Age : {Age}")
print(f"Gender : {Gender}")
print(f"Course : {Course}")
print("=" * 40)
numbers = (10, 20, 30, 40, 50)
for i in numbers:
    print(i)

numbers = (10, 20, 10, 30, 10, 40)
print(f"Count of 10 : {numbers.count(10)}")
print(f"Index of 30 : {numbers.index(30)}")