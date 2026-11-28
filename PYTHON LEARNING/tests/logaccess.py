import sys ; import math

# Practical 6 — Logical access control (10 marks)
# Create a basic access-control program.

# Ask the user for:
# - Their username.
# - Their age.
# - Whether they have an access pass.

# The program should grant access only when:
# - The username is "admin" AND
# - The user is at least 18 years old AND
# - They have an access pass.
# Otherwise, display an appropriate rejection message.

# Additional requirement: Use and, or and not somewhere in your program. You can use them to create additional checks or messages.

print("""
=======================================================
                     PRIVELEGES
=======================================================
""")
username = input("Enter your username: ")
age = int(input("Enter your age: "))
query = input("Do you have access? (Y/N)")

if query.upper() not in ["Y","N"]:
    print("Error enter yes or no!")
    sys.exit()

if query.upper() == "Y":
    access = True
else:
    access = False

if (username.strip() == "admin" or "Admin") and age >= 18 and access == True:
    print("Full Access Granted.")

elif (username.strip() == "admin" or "Admin") and age >= 18 and access == False:
    print("You are an admin with out access.")

elif (username.strip() == "admin" or "Admin") and age <= 17 and access == True:
    print("Who gave you access and most importantly, How the hell is your username admin?!")

elif age <= 17 and access == True:
    print("Underage: Access denied.")

elif age >= 18 and access == False:
    print("Access denied.")
print("""
=======================================================
                     PRIVELEGES
=======================================================
""")