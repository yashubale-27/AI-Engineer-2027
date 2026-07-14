num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 >= num2:
    print(f"{num1} is greater than or equal to {num2}")
elif num1 <= num2:
    print(f"{num1} is less than or equal to {num2}")
elif num1 != num2:
    print(f"{num1} is not equal to {num2}")
else:
    print(f"{num1} is equal to {num2}")