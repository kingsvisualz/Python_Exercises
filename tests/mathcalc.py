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

a = float(input("Enter your first number: "))
b = float(input("Enter your second number: "))
operator = input("Enter the operator: ")

while b == 0 and operator == "/":
    print("Error, can't divide by 0.")
    operator = input("Enter the operator: ")

while operator not in ["+","-","*","/","//","%","**"]:
    print("Error, Invalid operator selected. Try again")
    operator = input("Enter the operator: ")

result = 0
while result == 0:
    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        result = a / b
    elif operator == "//":
        result = a // b
    elif operator == "%":
        result = a % b
    elif operator == "**":
        result = a ** b
        
print(f"""
-------------------------------------------------------
                    CALCULATOR
-------------------------------------------------------
{a} {operator} {b} = {round(result,2)}
-------------------------------------------------------
                 ENTER ANOTHER VALUE!
-------------------------------------------------------
""")