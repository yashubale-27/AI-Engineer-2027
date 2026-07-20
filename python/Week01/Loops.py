count = 1
while count <=10:
    print(count)
    count += 1
print("  ")

count = 10
while count >= 1:
    print(count)
    count -= 1
print("  ")

for i in range(1, 11):
    print(i)

print("  ")

for i in range(1, 21, 2):
    print(i)

print("  ")

for i in range(2, 22, 2):
    print(i)

print("  ")

#multiplication table of 2
for i in range(1, 11):
    print(f"2 x {i} = {2*i}")
print("  ")

#sum of first 10 numbers
sum = 0
for i in range(1, 11):
    sum += i
print(f"The sum of the first 10 numbers is: {sum}")

#factorial of a number
sum = 1
num = int(input("Enter a number to find its factorial: "))
for i in range(1, num + 1):
    sum *= i
print(f"The factorial of {num} is: {sum}")