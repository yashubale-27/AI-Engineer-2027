""""""" printing the name """""""
name = "Yash"
print(name)

# Age 
Age = 20
print(Age)

#print CGPA
CGPA = 6.83
print(CGPA)

#adding two numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print(f"Sum of {num1} and {num2} is {num1 + num2}")

#Area of Rectangle
length = int(input("Enter length of rectangle: "))
width = int(input("Enter width of rectangle: "))
area = length * width
print(f"Area of rectangle is {area}")

#Celcius to Fahrenheit
celcius = int(input("Enter temperature in celcius: "))
fahrenheit = (celcius * 9/5) + 32
print(f"Temperature in Fahrenheit is {fahrenheit}")

#swap two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
a, b = b, a
print(f"After swapping: a = {a}, b = {b}")

#find square of a number
num = int(input("Enter a number: "))
print(f"Square of {num} is {num ** 2}")

#find cube of a number
num = int(input("Enter a number: "))   
print(f"Cube of {num} is {num ** 3 }")

#find remainder of a number
num1 = int(input("Enter first number: "))
print(f"Remainder of {num1} when divided by 2 is {num1 % 2}")