# #Area of a Trapezium
# length_a = int(input("Enter the length of a: "))
# length_b = int(input("Enter the length of b: "))
# height = int(input("Enter height: "))
# Area = 0.5 * (length_a + length_b) * height

# print(f"The area of a trapezium of height {height}cm, Length A {length_a}cm and, Length B {length_b}cm is {Area}cm.")


# number_of_students = 40
# boys = input("How many boys are in the class? ")
# girls = input("How many girls are in the class? ")


# if boys > 20:
#     print("There are more boys than girls.")
# else: print("There are more girls than boys.")


# if boys == 20:
#     print("The number of boys and girls are the same!")
# else: print("")


# Age Group of members
# print("==============  Welcome to Church  ==============\n")


# name = input("Enter your full name: ")
# age = int(input("Enter your age: "))

#My Method

# age1 = 13
# age2 = 19
# age3 = 39
# age4 = 50

# print(f"{name}, You are {age} years old.")
# if age < age1:
#         print("You are a member of the Children Department!")
# if age < age2 and age > age1:
#     print("You are a member of the Teenage Department!")
# if age < age3 and age > age2:
#         print("You are a member of the Youth Department!")
# if age > age3:
#         print("You are a member of the Adult Department!")


#Uncle Simon method

# if age <= 12:
#     group = "Children"
# elif age <= 19:
#     group = "Teenage"
# elif age <= 39:
#     group = "Youth"
# else:
#     group = "Adult"

# print(f"{name}, You are {age} years old. You are a member of the {group} department.")


# name = input("Enter your name: ")
# monthly_income = float(input("Enter monthly income "))
# food = float(input("How much have you spent on food recently? "))
# transportation = float(input("How much have you spent on transportation recently? "))
# data_and_subscriptions = float(input("How much have you spent on Data and subscriptions recently? "))
# other_expenses = float(input("How much have you spent on Other expenses recently? "))
# total_expenses = food + transportation + data_and_subscriptions + other_expenses
# balance = monthly_income - total_expenses
# if monthly_income > 0:
#     savings_rate = round((balance / monthly_income) * 100,2)
# else: savings_rate = 0
# spending_limit = float(input("Enter your monthly spending limit: "))
# biggest_expense = max(food,transportation,data_and_subscriptions,other_expenses)
# lowest_expense = min(food,transportation,data_and_subscriptions,other_expenses)

# if total_expenses > spending_limit:
#     overspending = True
# else: overspending = False

# group = ""
# group_2 = ""

# if biggest_expense == food:
#     group += "Food, "
# if biggest_expense == transportation:
#     group += "Transportation, "
# if biggest_expense == data_and_subscriptions:
#     group += "Data and Subscriptions, "
# if biggest_expense == other_expenses:
#     group += "Other Expenses, "

# if lowest_expense == food:
#     group_2 += "Food, "
# if lowest_expense == transportation:
#     group_2 += "Transportation, "
# if lowest_expense == data_and_subscriptions:
#     group_2 += "Data and Subscriptions, "
# if lowest_expense == other_expenses:
#     group_2 += "Other Expenses, "

# group = group[:-2]+"."
# group_2 = group_2[:-2]+"."

# print("===========================================\n")
# print("    Welcome to Personal Finance Tracker!\n")
# print("===========================================\n\n")

# print("===========================================\n")
# print("           FINANCIAL REPORT\n")
# print("===========================================\n\n")

# print(f"ACCOUNT HOLDER: {name}.")
# print(f"\nAccount Balance:      ${balance}.")
# print(f"\nMonthly Income:       ${monthly_income}.")
# print(f"\nTotal Expenses:       ${total_expenses}.")


# print("\n\n===========================================\n")
# print("         FINANCIAL INFORMATION\n")
# print("===========================================\n\n")

# print(f"Your monthly income is ${monthly_income}.")
# print(f"\nYou have spent a total of ${total_expenses} in the last month and your currrent balance is ${balance}.\n\nYour expenses include:\nFood: ${food}.\nTransport ${transportation}.\nData: ${data_and_subscriptions}.\nOther: ${other_expenses}.")


# print("\n\n===========================================\n")
# print("          EXTRA INFORMATION\n")
# print("===========================================\n\n")

# print(f"Biggest Expense: {group}\nLowest Expense: {group_2}\nSavings rate: {savings_rate}%.\nOverspending: {overspending}.")

# print("\n\n===========================================\n")
# print("        THANK YOU FOR USING OUR APP\n")
# print("===========================================\n\n")

# Check if a users name is not empty and the age is greater than or equal to 18.
# Check if the password is atleast 8 characters long and does not contain spaces.
# Check if a users email is not empty, contains '@' and ends with '.com'
# Check if username is a string, is not None, and is longer than 5 characters
# Check if the user is either an admin or a moderator, and  either they're not banned or they've verified their email

user_name = "Alison_c"
age = 18
email = "csquaresa27gmail.com"
password = "abc123"
role = "moderator"
banned = True
email_verified = True

if not user_name == "" and age >= 18:
    print("Your username is not empty and you are and adult.")
else:
    print("Your username can't be empty and you must be atleast 18 yrs old to log in.")
    
if len(password) >= 8 and password.count(" ") == 0:
    print("Your password has been verified.")
else:
    print("Your password must be atleast 8 characters long and contain no spaces.")
    
if "@" in email and email.endswith(".com"):
    print("Your email has been accepted.")
else:
    print("Your email must contain '@' and end with '.com'")
    
if isinstance(user_name,str) and user_name is not None and len(user_name) >= 5:
    print("Your username is valid.")
else:
    print("Your username contains errors")
    
if role.capitalize() == "Admin" or role.capitalize() == "Moderator" and not banned and email_verified:
    print("You are an admin/moderator, not banned and have verified your email.")
else:
    print("You are not an admin/moderator, You might be banned or have not verified your email.")

