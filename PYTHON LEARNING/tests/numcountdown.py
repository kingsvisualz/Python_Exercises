# Python loop practice
# Complete these in your code editor. Don't copy solutions from the internet.

# Level 1 · Beginner
# 1. Number filtering
# Use a for loop to print numbers from 1 to 50, but skip multiples of 3 using continue.

# Solution
# for x in range(1,51,3):
#     print(x)
    
# Level 1 · Beginner
# 2. Password checker
# Use while True to repeatedly request a password until the correct password is entered. Use break to exit.

# code = input("Enter your password.")
# password = "alison123"

# Solution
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
# while num > 0:
#     new_num = int(input("Enter your number: "))
#     x = num + new_num
#     num = x
#     if new_num == 0:
#         print(f"The sum of your values = {x}")
#         print("Goodbye")
#         break
    
# Level 2 · Intermediate
# 4. Multiplication table
# Use nested for loops to generate multiplication tables from 1 to 12.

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

import time
scores = [25,50,10,55,16,12,49,78,60,89,92,65,70]
average_score = sum(scores) / 13
highest_score = max(scores)
lowest_score = min(scores)
set = input("Do you want to see the passed or failed (P/F)")

print("The students with the following scores passed!")
for x in list(scores):
    if x < 50:
        continue
    time.sleep(0.5)
    print(f"{x}/100")
    break

print("\nThe students with the follwing scores failed!")
for x in list(scores):
    if x >= 50:
        continue
    time.sleep(0.5)
    print(f"{x}/100")
    break

print(f"""\nThe average score is: {average_score:.2f}
The highest score is: {highest_score}
The lowest score is: {lowest_score}""")


# Level 3 · Advanced
# 6. Menu-driven calculator
# Build a calculator that:
# - Displays addition, subtraction, multiplication, division and exit options.
# - Accepts user choices.
# - Performs the selected operation.
# - Handles division by zero.
# - Keeps running until the user chooses exit.
# Use while True, break and continue where appropriate.