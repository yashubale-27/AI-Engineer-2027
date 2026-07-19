'''
#even or odd
num = int(input("enter a number: "))
if num % 2 == 0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")

#positive or negative
num = int(input("enter a number: "))
if num > 0:
    print(f"{num} is a positive number")
elif num < 0:
    print(f"{num} is a negative number")
else:
    print(f"{num} is zero")

#voting eligibility
age = int(input("enter your age: "))
if age >= 18:
    print("You are eligible to vote")
else:
    print("you are not eligible to vote")


#largest of two numbers:

a = int(input("enter first number: "))
b = int(input("enter second number: "))
if a > b:
    print(f"{a} is greater than {b}")
else:
    print(f"{b} is greater than {a}")  
'''
#grade calculation:

maths = int(input("enter your Maths Marks: "))
science = int(input("enter your Science Marks: "))
social = int(input("enter your Social Marks: "))
hindi = int(input("enter your Hindi Marks: "))
print("  ")
print("  ")
print("--------Report Card-------")
print(f"Maths: {maths}")
print(f"Science: {science}")
print(f"Social: {social}")
print(f"Hindi: {hindi}")
total_marks = maths + science + social + hindi
print(f"Total Marks: {total_marks}")
avg = total_marks / 4
print(f"Average Marks: {avg}")
print(f"percentage: {avg}%")
if avg >= 90:
    print("Grade: A")
elif avg >= 80:
    print("Grade: B")
elif avg >= 70:
    print("Grade: C")
elif avg >= 60:
    print("Grade: D")
else:
    print("Grade: F")

print("--------End of Report Card-------")