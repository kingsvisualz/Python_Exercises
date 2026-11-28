# Exercise_A: "Random variables"
# Exercise_A = "\nname = 'Alison' \nage = 16 \ngpa = 3.5\nis_student = True"
# print("The first exercise is", Exercise_A,"\n")



# Exercise B: "Rectangle Area Calculator"
# length = input("Enter the length")
# width = input("Enter the width")
# Area = float(length) * float(width)
# print(f"The area of the shape of length, {length}cm and width, {width}cm is:", float(Area),"cm².")



# Exercise C: "Shopping Cart Program"
# item = input("What do you want to buy?")
# quantity = int(input("How many do you want to buy"))
# price = float(input("We've made the prices custom JUST FOR TODAY. Enter your desired price:"))
# Total = price * quantity * 2
# print(f"You have bought {quantity} {item} at ${price * 2} each.")
# print(f"Your grand total is: {Total}")



# Exercise D: "Madlibs Game"
# subject1 = input("Enter a highschool subject: eg: Math")
# adjective1 = input("Enter an adjective that of difficulty: eg: Difficult")
# adjective2 = input("Enter an emotion: eg: Favorite")
# subject2 = input("Enter another highschool subject: eg: Math")
# boolean = input("Enter either ""can or cannot"": ")

# print(f"One of my favourite subjects in high school was {subject1.lower()}. At first it was {adjective1.lower()} for me but I eventually got the hang of it. One of my {adjective2.lower()} memories was created by that subject. But now I like another subject called {subject2.lower()}. Although it {boolean.lower()} replace {subject1.lower()} I still enjoy both.")



# Exercise E: "Calculate the area and circumference of a circle"
# import math
# r = float(input("Enter the radius of the circle: "))
# pi = math.pi
# area = round(pi * r**2,2)
# circumference = round(2 * pi * r,2)

# print(f"The area is {area}cm².")
# print(f"The circumference is {circumference}cm.")

# Exercise E ii: "Calculate the length of a side of a right angled triangle"
# a = ((input("Enter the value of side A: If unknown, enter 'unknown'.")))
# b = ((input("Enter the value of side B: If unknown, enter 'unknown'.")))
# c = ((input("Enter the value of side C: If unknown, enter 'unknown'.")))

# if a != "unknown":
#     a = float(a)

# if b != "unknown":
#     b = float(b)

# if c != "unknown":
#     c = float(c)

# if c == "unknown":
#     length_of_c = math.sqrt(pow(a,2) + pow(b,2))
#     print(f"The length of side C is {length_of_c}cm.")

# if a == "unknown":
#     length_of_a = math.sqrt(pow(c,2) - pow(b,2))
#     print(f"The length of side A is {length_of_a}cm.")

# if b == "unknown":
#     length_of_b = math.sqrt(pow(c,2) - pow(a,2))
#     print(f"The length of side B is {length_of_b}cm.")

#Online if statement project
# online_query = (input("Are you online? (Y/N)"))

# if online_query == "Y":
#     print("The user is online.")
# else:
#     print("The user is offline.")



# Exercise F: "Python Calculator"

# num_1 = float(input("Enter the First number: "))
# operator = input("Enter the operator, (+,-,*,/): ")
# num_2 = float(input("Enter the Second number: "))


# if operator == "+":
#     result = round(num_1 + num_2,2)
#     operation = "sum"
#     process = "and"
# elif operator == "-":
#     result = round(num_1 - num_2,2)
#     operation = "difference"
#     process = "from"
# elif operator == "*":
#     result = round(num_1 * num_2,2)
#     operation = "product"
#     process = "and"
# elif operator == "/":
#     result = round(num_1 / num_2,2)
#     operation = "quotient"
#     process = "by"
# else:
#     result = "Choose a valid operator (+,-,*,/) and value for your numbers!!"

# print(result)


#Exercise G: "Weight converter Program"
#Convert kilograms to pounds or pounds to kilograms.

# unit = input("Enter what unit of weight you want to convert from: (Kg for Kilogram / Ibs for pounds)")
# measurement = float(input("Enter the weight value you would like to convert."))

# if unit == "Kg":
#     result = round(measurement * 2.20462262,2)
#     print(f"{measurement}kg to pounds is {result}Ibs.")
# else:
#     result = round(measurement * 0.45359237,2)
#     print(f"{measurement}ibs to kilograms is {result}kg.")


# Exercise H: "Weather Unit converter"
#Convert from Celsius to farenheit and vice versa.
import math
import sys
# Version A: Too simple

# unit_of_temperature = input("What unit woud like to convert to? (C for celsius or F for fahreinheit)")
# weather_value = float(input("Enter the temperature value: "))

# if unit_of_temperature.upper() == "C":
#     new_unit_value = (weather_value * 1.8) + 32
#     new_unit = "°F"
#     print(f"{weather_value}°{unit_of_temperature.upper()} = {math.ceil(new_unit_value)}{new_unit}")
# elif unit_of_temperature.upper() == "F":
#     new_unit_value = (weather_value - 32) / 1.8
#     new_unit = "°C"
#     print(f"{weather_value}°{unit_of_temperature.upper()} = {math.ceil(new_unit_value)}{new_unit}")
# else:
#     print("Choose a valid temperature unit: (C/F)")

# Version B: Minor errors and hardcore limitations

# unit_of_temperature = input("What unit woud like to convert from? ('C' for celsius or 'F' for fahreinheit or 'K' for kelvin)")

# if unit_of_temperature.upper() == "K":
#     desired_unit = input("Enter the unit you want to convert to ('C' for celsius or 'F' for fahreinheit)")

# elif unit_of_temperature.upper() == "C":
#     desired_unit = input("Enter the unit you want to convert to ('F' for fahreinheit or 'K' for kelvin)")

# elif unit_of_temperature.upper() == "F":
#     desired_unit = input("Enter the unit you want to convert to ('C' for celsius or 'K' for kelvin)")

# if desired_unit.upper() not in ["C", "F", "K"] or unit_of_temperature.upper() not in ["C", "F", "K"]:
#     print("Error: Invalid unit!, Enter a unit and try again.")

# weather_value = float(input("Enter the temperature value: "))

# if unit_of_temperature.upper() == "K" and desired_unit.upper() == "C":
#     new_unit_value = float(weather_value - 273.15)
#     new_unit = "C"
#     print(f"{weather_value}°{unit_of_temperature.upper()} = {round(new_unit_value,1)}°{new_unit}")

# elif unit_of_temperature.upper() == "K" and desired_unit.upper() == "F":
#     new_unit_value = float((weather_value - 273.15) * (9/5) + 32)
#     new_unit = "F"
#     print(f"{weather_value}°{unit_of_temperature.upper()} = {round(new_unit_value,1)}°{new_unit}")

# elif unit_of_temperature.upper() == "C" and desired_unit.upper() == "K":
#     new_unit_value = float(weather_value + 273.15)
#     new_unit = "K"
#     print(f"{weather_value}°{unit_of_temperature.upper()} = {round(new_unit_value,1)}°{new_unit}")

# elif unit_of_temperature.upper() == "C" and desired_unit.upper() == "F":
#     new_unit_value = float((weather_value * 1.8) + 32)
#     new_unit = "F"
#     print(f"{weather_value}°{unit_of_temperature.upper()} = {round(new_unit_value,1)}°{new_unit}")

# elif unit_of_temperature.upper() == "F" and desired_unit.upper() == "C":
#     new_unit_value = float((weather_value - 32) * (5/9))
#     new_unit = "C"
#     print(f"{weather_value}°{unit_of_temperature.upper()} = {round(new_unit_value,1)}°{new_unit}")

# elif unit_of_temperature.upper() == "F" and desired_unit.upper() == "K":
#     new_unit_value = float(((weather_value - 32) * (5/9)) + 273.15)
#     new_unit = "K"
#     print(f"{weather_value}°{unit_of_temperature.upper()} = {round(new_unit_value,1)}°{new_unit}")
# else:
#     print("Check your value")

# Version C: Perfected Version

# initial_temperature = (input("Enter the temperature value you want to convert. "))

# if initial_temperature.strip() == "":
#     print("Error insert a temperature value.")
#     sys.exit()

# elif initial_temperature == ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]:
#     print("Error: Enter numbers only")
#     sys.exit()
# else:
#     initial_temperature = float(initial_temperature)


# initial_unit = input("Enter the unit your current temperature is in ('C'/'F'/'K'). ")

# if initial_unit.upper() not in ["C", "F", "K"]:
#     print("Error, insert the unit of your temperature value. ('C'/'F'/'K')")
#     sys.exit()

# if initial_unit.upper() == "C":
#     final_unit = input("Enter the unit you would like to convert to ('F'/'K') ")
# elif initial_unit.upper() == "F":
#     final_unit = input("Enter the unit you would like to convert to ('C'/'K') ")
# else:
#     final_unit = input("Enter the unit you would like to convert to ('C'/'F') ")

# if final_unit.upper() not in ["C", "F", "K"]:
#     print("Error, insert a unit you would like to convert to. ('C'/'F'/'K')")
#     sys.exit()

# if initial_unit.upper() == final_unit.upper():
#     print("Can't convert to the same unit")
#     sys.exit()

# if initial_unit.upper() == "C" and initial_temperature < -273.15 or initial_unit.upper() == "K" and initial_temperature < 0 or initial_unit.upper() == "F" and initial_temperature < -459.67:
#     print("Error: Lowest value of temp reached. Try a higher value.")
#     sys.exit()


# if initial_unit.upper() == "C" and final_unit.upper() == ("F"):
#     final_temperature = ((initial_temperature * 1.8) + 32)
#     formula = f"""                            Formular
#                ({initial_temperature}°{initial_unit.upper()} * 1.8) + 32) = {round(final_temperature,1)}°{final_unit.upper()}.
#     """
# elif initial_unit.upper() == "C" and final_unit.upper() == ("K"):
#     final_temperature = (initial_temperature + 273.15)
#     formula = f"""                            Formular
#                ({initial_temperature}°{initial_unit.upper()} + 273.15 = {round(final_temperature,1)}°{final_unit.upper()}.
#     """
# elif initial_unit.upper() == "F" and final_unit.upper() == ("C"):
#     final_temperature = ((initial_temperature - 32) * (5/9))
#     formula = f"""                            Formular
#                ({initial_temperature}°{initial_unit.upper()} - 32) * (5/9)) = {round(final_temperature,1)}°{final_unit.upper()}.
#     """

# elif initial_unit.upper() == "F" and final_unit.upper() == ("K"):
#     final_temperature = (((initial_temperature - 32) * (5/9)) + 273.15)
#     formula = f"""                            Formular
#                ({initial_temperature}°{initial_unit.upper()} - 32) * (5/9) + 273.15) = {round(final_temperature,1)}°{final_unit.upper()}.
#     """

# elif initial_unit.upper() == "K" and final_unit.upper() == ("C"):
#     final_temperature = (initial_temperature - 273.15)
#     formula = f"""                            Formular
#                ({initial_temperature}°{initial_unit.upper()} - 273.15) = {round(final_temperature,1)}°{final_unit.upper()}.
#     """

# elif initial_unit.upper() == "K" and final_unit.upper() == ("F"):
#     final_temperature = ((initial_temperature - 273.15) * (9/5) + 32)
#     formula = f"""                            Formular
#                ({initial_temperature}°{initial_unit.upper()} - 273.15) * (9/5) + 32) = {round(final_temperature,1)}°{final_unit.upper()}.
#     """

# solution = f"\t\t\t{initial_temperature}°{initial_unit.upper()} = {round(final_temperature,1)}°{final_unit.upper()}\n\n"


# print("""
# ============================================================
#                     TEMPERATURE CONVERTER
# ============================================================
# """)

# print(solution)

# print(formula)

# print("""
# ============================================================
#                   THANK YOU FOR CHOOSING US
# ============================================================
# """)

