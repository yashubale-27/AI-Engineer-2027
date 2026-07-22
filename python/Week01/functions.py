def Area(length, width):
    return length * width

def Perimeter(length, width):
    return 2 * (length + width)

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b): 
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def greet(name):
    return f"Hello, {name}!"

def square(num):
    return num ** 2

def cube(num):
    return num ** 3

def even_or_odd(num):
    if num % 2 == 0:
        return f"{num} is even."
    else:
        return f"{num} is odd."

def largest_of_two(a,b):
    if a > b:
        return f"{a} is larger than {b}."
    elif b > a:
        return f"{b} is larger than {a}."
    else:
        return "Both numbers are equal."
    

print(Area(5, 3))
print(Perimeter(5, 3))
print(add(10, 5))
print(subtract(10, 5))
print(multiply(10, 5))
print(divide(10, 2))
print(greet("yash"))
print(even_or_odd(59))
print(square(20))
print(cube(3))
print(largest_of_two(50, 60))
