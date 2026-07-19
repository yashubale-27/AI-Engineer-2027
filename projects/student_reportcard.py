Name = input("Enter your name: ")
Roll_number = input("Enter your roll number: ")
Class = input("Enter your class: ")

maths = int(input("enter your Maths Marks: "))
if maths < 0 or maths > 100:
    print("Invalid Marks for Maths. Please enter marks between 0 and 100.")
    exit()
science = int(input("enter your Science Marks: "))
if science < 0 or science > 100:
    print("Invalid Marks for Science. Please enter marks between 0 and 100.")
    exit()
social = int(input("enter your Social Marks: "))
if social < 0 or social > 100:
    print("Invalid Marks for Social. Please enter marks between 0 and 100.")
    exit()
hindi = int(input("enter your Hindi Marks: "))
if hindi < 0 or hindi > 100:
    print("Invalid Marks for Hindi. Please enter marks between 0 and 100.")
    exit()
print("  ")
print("  ")
print("--------Student Report Card-------")
print(f"Name    : {Name}")
print(f"Roll Number: {Roll_number}")
print(f"Class   : {Class}")
print("-------------------------------")
print(f"Maths   : {maths}")
print(f"Science : {science}")
print(f"Social  : {social}")
print(f"Hindi   : {hindi}")
total_marks = maths + science + social + hindi
print("  ")
print(f"Total Marks : {total_marks}")
avg = total_marks / 4
print(f"Average Marks: {avg}")
print(f"percentage  : {avg}%")
if avg >= 90:
    print("Grade    : A")
elif avg >= 80:
    print("Grade    : B")
elif avg >= 70:
    print("Grade    : C")
elif avg >= 60:
    print("Grade    : D")
else:
    print("Grade    : F")
print("  ")
if avg >= 90:
    print("Remarks  : Excellent")
elif avg >= 80:
    print("Remarks  : Very Good")
elif avg >= 70:
    print("Remarks  : Good")
elif avg >= 60:
    print("Remarks  : Average")
else:
    print("Remarks  : Poor")

if avg <= 35:
    print("Result   : Fail")
    print("Better luck next time!")
else:
    print("Result   : Pass")
    print("Congratulations! You have passed the exam.")

print("--------End of Report Card-------")