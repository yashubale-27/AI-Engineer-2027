#fruits = ["apple", "banana", "jackfruit", "pomegranate", "lychi"]
#print(fruits[0])
#print(fruits[4])
#print(" ")
#marks = [10, 20, 30, 40, 50]
#for mark in marks:
#       print(mark)
#print("\n",min(marks))
#print("\n",max(marks))
#print("\n",sum(marks))
#
#average= sum(marks) / len(marks)
#print("\n",average)
#print(" ")

marks = []

for i in range(5):
    mark = int(input("enter marks: "))
    marks.append(mark)

print(marks)
print(sum(marks))
print(max(marks))
print(min(marks))
average= sum(marks) / len(marks)
print(average)    
