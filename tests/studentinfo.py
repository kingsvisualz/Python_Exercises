import sys ; import math

# Practical 1 — Student information system (10 marks)
# Create a program that:
# 1. Asks the user for their full name.
# 2. Asks for their age.
# 3. Asks for their school.
# 4. Asks whether they are currently a student.
# 5. Displays all the information using f-strings.
# 6. Displays the data type of each variable.

# Requirements:
# - Use at least four variables.
# - Use appropriate typecasting where necessary.
# - Make the output properly formatted.

print("""
=======================================================
              Student information system
=======================================================
""")
name = input("Enter your full name: ")
if name.strip() == "" or len(name) <= 2:
    print("Error! Enter your name")
    sys.exit()

age = int(input("Enter your age: "))
if age <= 0:
    print("Enter a valid age.")
    sys.exit()

is_student = input("Are you a student: (Y/N)")
if is_student.upper() not in ["Y","N"]:
    print("Invalid input. Enter 'Y' if you are a student or 'N' if not.")
    sys.exit()
if is_student.upper() == "Y":
    school = input("Enter the name of your school: ")
    if school.strip() == "":
        print("Enter your school's name")
        sys.exit()
    else:
        print(f"Welcome, {name}.")
        print(f"You are currently {age} years old.")
        print(f"You are a student and currently attend {school}.")
else:
    print(f"Welcome, {name}.")
    print(f"You are currently {age} years old.")
    print("You are not a student.")
print("""
=======================================================
            Thank you for checking us out!
=======================================================
""")