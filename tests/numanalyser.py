import sys ; import math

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

print("""
=======================================================
                  NUMBER ANALYSER
=======================================================
""")

x = int(input(("Enter an integer: ")))

if x > 0:
    pos_neg_zero = "Positive"
elif x < 0:
    pos_neg_zero = "Negative"
else:
    pos_neg_zero = "Zero"
even_odd = "Even" if x % 2 == 0 else "odd"
absoluteness = abs(x)
square = pow(x,2)
if x > 0:
    root = round(math.sqrt(x),2)
else:
    root = "Undefined"

print(f"""
Number = {x}
{x} is {pos_neg_zero}.
{x} is {even_odd}.
Absolute value of {x} = {absoluteness}.
{x} Square = {round(square,2)}.
Square root of {x} = {root}.
""")

print("""
=======================================================
                  ENTER ANOTHER NUMBER
=======================================================
""")