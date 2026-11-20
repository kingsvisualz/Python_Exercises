print("\n\n============================================================================================================================================================================================================================\n")
print("A Variable is a container for a value(string, integer, float, boolean). A variable behaves as if it is the value it contains.")
print("\n============================================================================================================================================================================================================================\n\n")


print("There a 5 types of Variables. They are:")
print("\n1. Strings are a series of characters enclosed in either single or double quotes. Strings can be used to store text and numeric data.\n")

#Strings.
print("Examples:")
first_name = "Alison"
email = "alisonc234.com"

print(f"Hello, {first_name}")
print(f"Your email is {email}")

print("\n\n2. Integers are whole numbers without a decimal point. Integers can be used to store numeric data.\n")

#Integers
print("Examples:")
age = 16
games_played = 10
num_of_gamers = 5
print(f"You must be {age} years old to learn Python.")
print(f"Your game has {num_of_gamers} players online.")

print("\n\n3. Floats are numbers with a decimal point. Floats can be used to store numeric data.\n")

#Floats
print("Examples:")
price = 10.99
temperature = 25.5
print(f"The item costs ${price}.")
print(f"The temperature is {temperature}°C.")

print("\n\n4. Booleans are a data type that can have one of two values: True or False. Booleans can be used to store logical data.\n")

#Booleans
print("Examples:")
is_student = True
for_sale = False
is_online = True

if is_student:
    print("You are a student.")
else:
    print("You are not a student.")

if for_sale:
    print("The item is for sale.")
else:
    print("The item is not for sale.")

if is_online:
    print("You are online.")
else:
    print("You are not online.")

print("\n\n5. None is a special data type in Python that represents the absence of a value or a null value. It is often used to indicate that a variable has no value or that a function does not return anything.\n")

Book = None
print("Examples:")
print("The data type of Book is:", type(Book))

#Typecasting
print("\n\n============================================================================================================================================================================================================================\n")
print("Typecasting is the process of converting a variable from one data type to another. In Python, you can use the built-in functions int(), float(), str(), and bool() to perform typecasting..")
print("\n============================================================================================================================================================================================================================\n\n")

name = "Alison"
age = 16
gpa = 3.5
is_student = True

type(name)
type(age)
type(gpa)
type(is_student)

print("Examples:")
print("The data type of name is", type(name))
print("The data type of age is", type(age))
print("The data type of gpa is", type(gpa))
print("The data type of is_student is", type(is_student))

age = float(age)
name = bool(name)
print("\nThe data type of age after typecasting is", type(age))
print("The new value of age after typecasting is:", age)
print("\nThe data type of name after typecasting is", type(name))
print("The new value of name after typecasting is:", name, "\n\nNote: The value of name is True because it is a non-empty string ie. 'Alison'. In Python, any non-empty string is considered True when converted to a boolean value but if it were an empty string eg. '', it would be False.")

#Input
print("\n\n============================================================================================================================================================================================================================\n")
print("Input is a function that prompts the user to enter data and it returns the entered data as a string.")
print("\n============================================================================================================================================================================================================================\n\n")

print("\nExample:")

# location = input("Where are you at? ")
# name = input("What is your name? ")
# print(f"Good day, {name}. {location} is a nice place to be. Welcome back to python.")

print("\nNote: '(f:)' f string is best used when you want to insert a variable you have created. Otherwise it's not the only method.")

print("\nSince all the input values are strings, they can be typecasted into integers or other types to serve a purpose. Example a user inputs his age and it is typecasted into an integer to calculate his next birthday.")

# print("\nExample: 1")
# years = input("Enter your age")
# print("The data type of age before typecasting user input is", type(years))

# print("\nExample 2:")
# print("The data type of age after typecasting user input to integer(int) is", type(int(years)))
# print(f"Now we can solve the users age in the next 2 years if he is currently {years}. \nHis age will be",(int(years) + 2), "by next two years.")

#Arithmetic operators and Math functions.
print("\n============================================================================================================================================================================================================================\n")
print("Arithmetic Operators.")
print("\n============================================================================================================================================================================================================================\n")

print("There are multiple arithmetic operators and each has a symbol. They are:\n1. Addition operator. \n2. Subtraction operator. \n3. Division operator. \n4. Multiplication operator.\n\n" \
"There are two assignment operators." \
"\n1. Standard assignment operator: This method of assigment stores a value into a variable using a basic assignment operator, most commonly a single equals sign (=).\nExample (Code):\nfriend = 12\nfriend = friend + 2\nprint(friend)\n\nOutput:\n13\n"

"\n2. Augmented assigment operator: This method of assigment stores a value into a variable using a shortened or augmented assignment operator, most commonly an operator in front of a single equals sign (+=).\nExample (Code):\n\nfriend = 12\nfriend += 1\nprint(friend)\n\nOutput:\n13\n")

print("Basic Operators\n+ = Addition operator\n- = Subtraction operator\n* = Multiplication operator\n/ = Division operator\n** = Exponential or raised to power\n% = Modular" \
"\n\nExample of modular (Code):\nremainder = friend % 3\n\nOutput:\n2 (The remainder of 14/3 is 2).\n\nNote: the modular can be used to check if a number is even or odd ie. when divided by 2 if it gives 0, it is even but if not 0 it is odd.\n")

print("\n============================================================================================================================================================================================================================\n")
print("Built in Math related functions")
print("\n============================================================================================================================================================================================================================\n")

print("Built in Math related functions\n\n" \
"1. Round: Used to round off a float to the nearest whole number.\n\nExample(Code):\nx=2.8\ny=-5\nz=5.5\nprint(round(x))\n\nOutput:\n3\n\n" \
"2. Absolute: used to obtain the postive equivalent of the value of an integer even when negative.\n\nExample:\nx=2.8\ny=-5\nz=5.5\nprint(abs(y))\n\nOutput:\n5 (postive value)\n\n" \
"3. Power: Used to raised a number to the power of another.\n\nExample:\nx=2.8\ny=-5\nz=5.5\nprint(round(pow(x,z))) (I have to use round since the operation led to long decimal part.)\n\nOutput:\n288\n\n" \
"4. Max: To identify the highest value in a set of integers.\n\nExample:\nx=2.8\ny=-5\nz=5.5\n\nprint(max(x,y,z))\n\nOutput:\n5.5\n\n" \
"5. Min: To identify the lowest value in a set of integers.\n\nExample:\nx=2.8\ny=-5\nz=5.5\n\nprint(min(x,y,z))\n\nOutput:\n-5\n\n")

print("\n============================================================================================================================================================================================================================\n")
print("Imported Math related functions")
print("\n============================================================================================================================================================================================================================\n")

print("To obtain some Math values we can us the import function at the top of the code editor. We must import specifically the math function. The function must not be at the top of the code editor but MUST be before the line where you want to use its operators. For an example, They are used as follows:\n\n1. Code:\nimport math\n\nprint(math.pi)\n\nOutput:\n3.141592653589793\n\n2. Code:\nimport math\nx = math.cos(math.radians(60))\nprint(round(x,2))\n\nOutput 0.5")
print("\n\nOther imported math functions include:\n1. math.pi() For obtaining the value of pi.\n2. math.e() For obtaining the exponential constant.\n3. math.sqrt() For finding the squareroot of numbers.\n4. math.ceil() For rounding float values up.\n4. math.floor() For rounding float values down.")

print("\n============================================================================================================================================================================================================================\n")
print("If statements")
print("\n============================================================================================================================================================================================================================\n")

print("""1. An if statement is used to execute code only when a condition is True; otherwise, it skips the code using (elif) or does something else using (else).
1st Example(Code):

height = float(input("Enter your height in metres: "))

if height >= 2:
    print("You are tall (Not so tall btw).)


    
2. If the if condition is not met/false(i.e the user enters a height below 2 nothing happens until we add else to the if statement).
2nd Example(Code):

height = float(input("Enter your height in metres: "))

if height >= 2:
    print("You are tall (Not so tall btw).)


    
3. We can check more than one condition before arriving at the else statement by using elseif (shortened to elif). You can add as many as possible.

3rd Example(Code):

height = float(input("Enter your height in metres: "))

if height >= 2:
    print("You are tall (Not so tall btw).)
elif height = 0:
    print("Someone check on bro.")
elif height >= 5:
    print("What? - Joe Biden.")
else:
    print("You are short asf bro lmao.")
    
    
Note: the position of the statements matter, if the first if statement is true python skips all the elif statements after it. Therefore if a user enter their height to be 5, the first statement is going to be executed regardless of the fifth one. To avoid this that statement can be move to the top and its elif is changed to an if and the previous first statement is changed to elif.

Example (Code):

height = float(input("Enter your height in metres: "))

if height >= 5:
    print("What? - Joe Biden.")
elif height >= 2:
    print("You are tall (Not so tall btw).)
elif height = 0:
    print("Someone check on bro.")
else:
    print("You are short asf bro lmao.")
""")   