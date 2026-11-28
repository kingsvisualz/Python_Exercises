import sys ; import math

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

print("""
=======================================================
                    CALCULATOR
=======================================================
""")

a = float(input("Enter your first number: "))
b = float(input("Enter your second number: "))

if b == 0:
    operator = input("Enter the operator: (( + for addition), ( - for subtraction), ( * for multiplication), ( // for Floor division), ( % for Modulo), ( ** for Exponentiation))")
    if operator == "/":
        print("Error, can't divide by 0.")
        sys.exit()
else:
    operator = input("Enter the operator: (( + for addition), ( - for subtraction), ( * for multiplication), ( / for division), ( // for Floor division), ( % for Modulo), ( ** for Exponentiation))")

    if operator == "/":
        result = a / b

if operator not in ["+","-","*","/","//","%","**"]:
    print("Error, Invalid operator selected. Try again")
    sys.exit()

if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif operator == "//":
    result = a // b
elif operator == "%":
    result = a % b
elif operator == "**":
    result = a ** b

print(f"{a} {operator} {b} = {round(result,2)}")

print("""
=======================================================
                 ENTER ANOTHER VALUE!
=======================================================
""")