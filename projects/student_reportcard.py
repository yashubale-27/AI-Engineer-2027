def stud_details():
    name = input("Enter your name: ")
    roll_number = input("Enter your roll number: ")
    student_class = input("Enter your class: ")

    return name, roll_number, student_class

name, roll, student_class = stud_details()

def get_valid_marks(subject):
    while True:
        marks = int(input(f"Enter {subject} Marks: "))

        if 0 <= marks <= 100:
            return marks
        else:
            print("Invalid Marks! Enter marks between 0 and 100.")
maths = get_valid_marks("Maths")
science = get_valid_marks("Science")
social = get_valid_marks("Social")
hindi = get_valid_marks("Hindi")

def calculate_total_marks(maths, science, social, hindi):
    Total = maths + science + social + hindi
    return Total

def calculate_avg(Total):
    Average = Total / 4
    return Average

def calculate_grade(Average):
    if Average >= 90:
        return "A"
    elif Average >=80:
        return "B"
    elif Average >= 70:
        return "C"
    elif Average >= 50:
        return "D"
    else: 
        return "F"
def calculate_result(Average):
    if Average >= 50:
        return "pass"
    else:
        return "fail"
def print_report(name, roll, student_class,
                 maths, science, social, hindi,
                 total, average, grade, result):

    print("\n" + "=" * 40)
    print("         STUDENT REPORT CARD")
    print("=" * 40)

    print(f"Name          : {name}")
    print(f"Roll Number   : {roll}")
    print(f"Class         : {student_class}")

    print("-" * 40)
    print(f"Maths         : {maths}")
    print(f"Science       : {science}")
    print(f"Social        : {social}")
    print(f"Hindi         : {hindi}")

    print("-" * 40)
    print(f"Total Marks   : {total}/400")
    print(f"Average       : {average:.2f}%")
    print(f"Grade         : {grade}")
    print(f"Result        : {result.upper()}")

    print("=" * 40)

total = calculate_total_marks(maths, science, social, hindi)
average = calculate_avg(total)
grade = calculate_grade(average)
result = calculate_result(average)

print_report(
    name, roll, student_class,
    maths, science, social, hindi,
    total, average, grade, result
)