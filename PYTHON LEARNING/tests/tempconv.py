import sys ; import math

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

print("""
=======================================================
                TEMPERATURE CONVERTER
=======================================================
""")

c = int(input("Enter your temperature in Celsius: "))
if c < -273.15:
    print("Enter a higher value.")
    sys.exit()

unit = input("Would you like to convert to Fahreinehit 'F' or to Kelvin 'K'")
if unit.upper() not in ["F","K"]:
    print("Error: Enter the unit you want to convert to (F/K)")
    sys.exit()

if unit.upper() == "F":
    temp = (9/5)*c + 32
    new_unit = "F"
else:
    temp = c + 273.15
    new_unit = "K"

print(f"""
{c}°C = {temp}°{new_unit}
""")

print("""
=======================================================
                TEMPERATURE CONVERTER
=======================================================
""")