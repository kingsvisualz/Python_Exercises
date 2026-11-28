import sys ; import math
# SECTION B — PRACTICAL PROGRAMMING (60 MARKS)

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

# print("""
# =======================================================
#               Student information system
# =======================================================
# """)
# name = input("Enter your full name: ")
# if name.strip() == "" or len(name) <= 2:
#     print("Error! Enter your name")
#     sys.exit()

# age = int(input("Enter your age: "))
# if age <= 0:
#     print("Enter a valid age.")
#     sys.exit()

# is_student = input("Are you a student: (Y/N)")
# if is_student.upper() not in ["Y","N"]:
#     print("Invalid input. Enter 'Y' if you are a student or 'N' if not.")
#     sys.exit()
# if is_student.upper() == "Y":
#     school = input("Enter the name of your school: ")
#     if school.strip() == "":
#         print("Enter your school's name")
#         sys.exit()
#     else:
#         print(f"Welcome, {name}.")
#         print(f"You are currently {age} years old.")
#         print(f"You are a student and currently attend {school}.")
# else:
#     print(f"Welcome, {name}.")
#     print(f"You are currently {age} years old.")
#     print("You are not a student.")
# print("""
# =======================================================
#             Thank you for checking us out!
# =======================================================
# """)



# Practical 2 — Mathematical calculator (10 marks)
# Create a program that asks the user to enter two numbers.

# Your program must display:
# 1. Addition.
# 2. Subtraction.
# 3. Multiplication.
# 4. Division.
# 5. Floor division.
# 6. Modulo.
# 7. First number raised to the power of the second number.
# Additional requirement: Your program should not crash if the user enters zero as the second number and attempts division.

#print("""
# =======================================================
#                     CALCULATOR
# =======================================================
# """)

# a = float(input("Enter your first number: "))
# b = float(input("Enter your second number: "))

# if b == 0:
#     operator = input("Enter the operator: (( + for addition), ( - for subtraction), ( * for multiplication), ( // for Floor division), ( % for Modulo), ( ** for Exponentiation))")
#     if operator == "/":
#         print("Error, can't divide by 0.")
#         sys.exit()
# else:
#     operator = input("Enter the operator: (( + for addition), ( - for subtraction), ( * for multiplication), ( / for division), ( // for Floor division), ( % for Modulo), ( ** for Exponentiation))")

#     if operator == "/":
#         result = a / b

# if operator not in ["+","-","*","/","//","%","**"]:
#     print("Error, Invalid operator selected. Try again")
#     sys.exit()

# if operator == "+":
#     result = a + b
# elif operator == "-":
#     result = a - b
# elif operator == "*":
#     result = a * b
# elif operator == "//":
#     result = a // b
# elif operator == "%":
#     result = a % b
# elif operator == "**":
#     result = a ** b

# print(f"{a} {operator} {b} = {round(result,2)}")

# print("""
# =======================================================
#                  ENTER ANOTHER VALUE!
# =======================================================
# """)


# Practical 3 — Grade evaluation system (10 marks)
# Create a grading program that:
# 1. Accepts a student's name.
# 2. Accepts their examination score.
# 3. Determines their grade using the following grading system.

# Score	        Grade
# 80–100	    A
# 70–79	        B
# 60–69	        C
# 50–59	        D
# 40–49	        E
# 0–39	        F

# Your program should also:
# - Print the student's name.
# - Print their score.
# - Print their grade.
# - Print whether they passed or failed.
# Important: Reject scores below 0 or above 100.


# print("""
# =======================================================
#                 GRADE EVALUATION SYSTEM!
# =======================================================
# """)

# name = input("Enter your full name: ")
# if name == "" or len(name) == 2:
#     print("Error! Enter your full name.")
#     sys.exit()

# score = float(input("Enter your examination score: "))
# if score > 100 or score < 0:
#     print("Error, your exam score can't be lower than 0 or higher than 100.")
#     sys.exit()

# if 80 <= score <=100:
#     grade = "A"
#     status = "You passed the exam!!!"
# elif 70 <= score <=79:
#     grade = "B"
#     status = "You passed the exam!!"
# elif 60 <= score <=69:
#     grade = "C"
#     status = "You passed the exam!"
# elif 50 <= score <=69:
#     grade = "D"
#     status = "You failed the exam!"
# elif 40 <= score <=49:
#     grade = "E"
#     status = "You failed the exam!!"
# elif 0 <= score <=39:
#     grade = "F"
#     status = "You failed the exam!!!"

# print(f"""
# Student name: {name.title()}.
# Score: {score}.
# Grade: {grade}.
# """)

# print(f"""
# =======================================================
#                    {status.upper()}
# =======================================================
# """)


# Practical 4 — Number analyser (10 marks)
# Write a program that accepts an integer from the user and determines:
# 1. Whether it is positive, negative or zero.
# 2. Whether it is even or odd.
# 3. Its absolute value.
# 4. Its square.
# 5. Its square root, if the number is non-negative.

# Requirements:
# - Use if, elif and else.
# - Use the modulo operator.
# - Use at least one imported mathematical function.
# - Display the results clearly.

# print("""
# =======================================================
#                   NUMBER ANALYSER
# =======================================================
# """)

# x = int(input(("Enter an integer: ")))

# if x > 0:
#     pos_neg_zero = "Positive"
# elif x < 0:
#     pos_neg_zero = "Negative"
# else:
#     pos_neg_zero = "Zero"
# even_odd = "Even" if x % 2 == 0 else "odd"
# absoluteness = abs(x)
# square = pow(x,2)
# if x > 0:
#     root = round(math.sqrt(x),2)
# else:
#     root = "Undefined"

# print(f"""
# Number = {x}
# {x} is {pos_neg_zero}.
# {x} is {even_odd}.
# Absolute value of {x} = {absoluteness}.
# {x} Square = {round(square,2)}.
# Square root of {x} = {root}.
# """)

# print("""
# =======================================================
#                   ENTER ANOTHER NUMBER
# =======================================================
# """)


# Practical 5 — Temperature converter (10 marks)
# Create a temperature converter that accepts a temperature in Celsius and converts it to:
# - Fahrenheit.
# - Kelvin.

# Formulas:
# F = {9}/{5}C + 32
# K = C + 273.15

# Your program must:
# 1. Accept the temperature from the user.
# 2. Convert the input into a suitable numeric type.
# 3. Calculate both conversions.
# 4. Display the results to two decimal places.
# 5. Handle an empty input without crashing.

# print("""
# =======================================================
#                 TEMPERATURE CONVERTER
# =======================================================
# """)

# c = int(input("Enter your temperature in Celsius: "))
# if c < -273.15:
#     print("Enter a higher value.")
#     sys.exit()

# unit = input("Would you like to convert to Fahreinehit 'F' or to Kelvin 'K'")
# if unit.upper() not in ["F","K"]:
#     print("Error: Enter the unit you want to convert to (F/K)")
#     sys.exit()

# if unit.upper() == "F":
#     temp = (9/5)*c + 32
#     new_unit = "F"
# else:
#     temp = c + 273.15
#     new_unit = "K"

# print(f"""
# {c}°C = {temp}°{new_unit}
# """)

# print("""
# =======================================================
#                 TEMPERATURE CONVERTER
# =======================================================
# """)

# Practical 6 — Logical access control (10 marks)
# Create a basic access-control program.

# Ask the user for:
# - Their username.
# - Their age.
# - Whether they have an access pass.

# The program should grant access only when:
# - The username is "admin" AND
# - The user is at least 18 years old AND
# - They have an access pass.
# Otherwise, display an appropriate rejection message.

# Additional requirement: Use and, or and not somewhere in your program. You can use them to create additional checks or messages.

print("""
=======================================================
                     PRIVELEGES
=======================================================
""")
username = input("Enter your username: ")
age = int(input("Enter your age: "))
access = input("Do you have access? (Y/N)").upper() == "Y"
if access() not in ["Y","N"]:
    print("Enter (Y/N)")
    sys.exit()


if username == "admin" and age >= 18 and access:
    print("Full Access Granted.")

print("""
=======================================================
                     PRIVELEGES
=======================================================
""")