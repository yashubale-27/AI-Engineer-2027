#Find Simple Interest
principal = int(input("Enter principal amount: "))
rate = int(input("Enter rate of interest: "))
time = int(input("Enter time period: "))
simple_interest = (principal * rate * time) / 100
print(f"Simple Interest is {simple_interest}")

#Find Compound Interest
principal = int(input("Enter principal amount: "))
rate = int(input("Enter rate of interest: "))
time = int(input("Enter time period: "))
compound_interest = principal * (1 + rate/100) ** time - principal
print(f"Compound Interest is {compound_interest}")

#BMI Calculator
weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))
bmi = weight / (height ** 2)
print(f" BMI is {bmi}")

#percentage Calculator
marks_obtained = int(input("Enter marks obtained: "))
total_marks = int(input("Enter total marks: "))
percentage = marks_obtained / total_marks
print(f"Percentage is {percentage * 100}%")


#Average of 5 numbers 
num1 = int(input("Enter first number: ")) 
num2 = int(input("Enter second number: ")) 
num3 = int(input("Enter third number: ")) 
num4 = int(input("Enter fourth number: ")) 
num5 = int(input("Enter fifth number: ")) 
average = (num1 + num2 + num3 + num4 + num5) / 5
print(f"Average is {average}")

#Area of Circle
radius = float(input("Enter radius of circle: "))
pi = 3.14
area = pi * (radius ** 2)
print(f"Area of circle is {area}")

#perimeter of Circle
radius = float(input("Enter radius of circle: "))
pi = 3.14
perimeter = 2 * pi * radius
print(f"Perimeter of circle is {perimeter}")

#electricity bill calculator
units = int(input("Enter number of units consumed: "))
fixed_charge_per_unit = 50
if units <= 100:
    bill = units * fixed_charge_per_unit
else:
    bill = (100 * fixed_charge_per_unit) + ((units - 100) * fixed_charge_per_unit * 1.5)
print(f"Electricity bill is {bill}")