#numbers = set()
#for i in range(1, 6):
#    num = int(input("Enter a number: "))
#    numbers.add(num)

#print(numbers) 
python_students = {"Yash", "Rahul", "Amit", "Sneha"}

ml_students = {"Yash", "Amit", "Priya", "Neha"}

all_students = python_students.union(ml_students)
print("All students:", all_students)
common_students = python_students.intersection(ml_students)
print("Common students:", common_students)
python_only_students = python_students.difference(ml_students)
print("Students only in Python course:", python_only_students)
ml_only_students = ml_students.difference(python_students)
print("Students only in ML course:", ml_only_students)

students = ["Yash", "Rahul", "Yash", "Amit", "Rahul", "Sneha", "Amit"]
print(set(students))