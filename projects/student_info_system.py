Name = input("Enter your name: ")
Age = int(input("Enter your age: "))
City = input("Enter your city: ")
phone = input("Enter phone number: ")

if (
    len(phone) == 10
    and phone.isdigit()
    and phone[0] in "6789"
):
    print("Valid phone number")
else:
    print("Invalid phone number")

email = input("Enter email: ")

if (
    email.count("@") == 1
    and "." in email.split("@")[1]
    and " " not in email
):
    print("Valid Email")
else:
    print("Invalid Email")
print("Student Information:")
print("--------------------")
print(f"Name: {Name}")
print(f"Age: {Age}")
print(f"City: {City}")
print(f"Phone: {phone}")
print(f"Email: {email}")
print("--------------------")