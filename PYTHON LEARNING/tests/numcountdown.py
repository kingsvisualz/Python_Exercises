# Python loop practice
# Complete these in your code editor. Don't copy solutions from the internet.

# Level 1 · Beginner
# 1. Number filtering
# Use a for loop to print numbers from 1 to 50, but skip multiples of 3 using continue.

# Solution
# for x in range(1,51):
#     if  x % 3 == 0:
#         continue
#     print(x)
    
# Level 1 · Beginner
# 2. Password checker
# Use while True to repeatedly request a password until the correct password is entered. Use break to exit.

# Solution
# code = input("Enter your password.")
# password = "alison123"

# while True:
#     if code == password:
#         print("Access Granted!")
#         break
#     else:
#         print("Access Denied.")
#         code = input("Enter your password.")

# Level 2 · Intermediate
# 3. Number accumulator
# Keep accepting numbers from the user until they enter 0. Calculate and display the sum of all the numbers entered.

# Solution
# num = int(input("Enter your number: "))
# num_2 = 0

# while num > 0:
#     num_2 += num
#     print(num_2)
#     num = int(input("Enter your number: "))
        
#     if num == 0:
#         print(f"The sum of your numbers: {num_2}")
#         break
    
# Level 2 · Intermediate
# 4. Multiplication table
# Use nested for loops to generate multiplication tables from 1 to 12.

# Solution
# for x in range(1,13):
#     for y in range(1,13):
#         print(f"{x} x {y} = {x * y}")

# Level 3 · Advanced
# 5. Student score analyser
# Given a list of student scores, use a loop to:
# - Count the number of passing students (50 and above).
# - Count the number of failing students.
# - Calculate the average score.
# - Find the highest score.
# Do not use max(), min() or sum().

# scores = [25,50,10,55,16,12,49,78,60,89,92,65,70]
# passing_students = 0
# failing_students = 0
# sum = 0
# average_score = 0
# highest_score = scores[0]

# for score in scores:
#     if score >= 50:
#         passing_students += 1
#     else:
#         failing_students += 1
#     sum += score
#     if score > highest_score:
#         highest_score = score
# average_score = sum / len(scores)

# print(f"""
# Passing Students: {passing_students}
# Failing Student: {failing_students}
# Average Score: {average_score:.2f}%
# Highest Score: {highest_score}
# """)
#Bro i have no idea how to calc highest score.


# Level 3 · Advanced
# 6. Menu-driven calculator
# Build a calculator that:
# - Displays addition, subtraction, multiplication, division and exit options.
# - Accepts user choices.
# - Performs the selected operation.
# - Handles division by zero.
# - Keeps running until the user chooses exit.
# Use while True, break and continue where appropriate.

while True:
    x = input("Enter a number: (Press 'Q' to quit)")
    if x.upper() == "Q":
        print("Goodbye: See you again.")
        break
    
    while not x.replace(".","",1).replace("-","",1).isdigit():
        print(f"{x} is not valid. Try again.")
        x = input("Enter a number: ")
        
    x = float(x)

    y = input("Enter another number: (Press 'Q' to quit)")
    if y.upper() == "Q":
        print("Goodbye: See you again.")
        break

    while not y.replace(".","",1).replace("-","",1).isdigit():
        print(f"{y} is not valid. Try again.")
        y = input("Enter another number: ")
        
    y = float(y)

    operation = input("'+' for addition, '-' for subtraction, '*' for multiplication, '/' for division or, 'Q' to quit.")
    while operation.upper() not in ["+","-","*","/","Q"]:
        print(f"{operation} is not valid, Try again.")
        operation = input("'+' for addition, '-' for subtraction, '*' for multiplication, '/' for division or, 'Q' to quit.")

    if operation.upper() == "Q":
        print("Goodbye: See you again.")
        break

    if operation.upper() == "+":
        solution = x + y
        print(f"{x} {operation} {y} = {solution}")
    elif operation.upper() == "-":
        solution = x - y
        print(f"{x} {operation} {y} = {solution}")
    elif operation.upper() == "*":
        solution = x * y
        print(f"{x} {operation} {y} = {solution}")
    elif operation.upper() == "/":
        if y == 0:
            print("Error, can't divide by 0.")
        else:
            solution = x / y
            print(f"{x} {operation} {y} = {solution}")