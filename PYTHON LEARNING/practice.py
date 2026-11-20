from copy import replace


print("""Your Learning Path:
\t-Python Basics
\t-Data Engineering
\t-AI\n""")

name = ("Nnamdi Alison")

#Using the storage function to store a name and print it out
print("My name is", name)
print(name, "is learining Python")
print(name, "wants to become a Python expert")

email = ("datawithbaraa.com")
print("\ninfo@",email)
print("support@",email)
print("www.",email)

#name = input("\nEnter your name: ")
#country = input("Enter your country: ")
#print("Greetings", name, "from", country)

#DataTypes and Functions
text = "Apple"
number = 10

print(type("text"))
print(type(number))

print(len(text))
print(text.upper())

# Using Variables in Python
age = 16
height = 2.02
name = "Nnamdi Alison"
Are_you_a_student = True
x = None

print("\nYour name is", name) 
print("Your age is", age)
print("Your height is", height)
print("Are you a student?", Are_you_a_student)
print("x is", x)

print("\nThe data type of name is", type(name))
print("The data type of age is", type(age))
print("The data type of height is", type(height))
print("The data type of Are_you_a_student is", type(Are_you_a_student))
print("The data type of x is", type(x))

print("\nThe length of name is", len(name))


print("You age is:", 2 + int(age))
print("Your age is:", age)
print(type(age))

#Using the .replace() method to format a phone number
phone = "+49 (176) 123-4567"
print(phone.replace("+","00").replace("(","").replace(")","").replace("-","").replace(" ",""))