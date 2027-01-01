import sys; import math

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


print("""
=======================================================
                GRADE EVALUATION SYSTEM!
=======================================================
""")

name = input("Enter your full name: ")
if name == "" or len(name) == 2:
    print("Error! Enter your full name.")
    sys.exit()

score = float(input("Enter your examination score: "))
if score > 100 or score < 0:
    print("Error, your exam score can't be lower than 0 or higher than 100.")
    sys.exit()

if 80 <= score <=100:
    grade = "A"
    status = "You passed the exam!!!"
elif 70 <= score <=79:
    grade = "B"
    status = "You passed the exam!!"
elif 60 <= score <=69:
    grade = "C"
    status = "You passed the exam!"
elif 50 <= score <=69:
    grade = "D"
    status = "You failed the exam!"
elif 40 <= score <=49:
    grade = "E"
    status = "You failed the exam!!"
elif 0 <= score <=39:
    grade = "F"
    status = "You failed the exam!!!"

print(f"""
Student name: {name.title()}.
Score: {score}.
Grade: {grade}.
""")

print(f"""
=======================================================
                   {status.upper()}
=======================================================
""")