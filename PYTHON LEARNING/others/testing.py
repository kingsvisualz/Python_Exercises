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

# user_name = "Alison_c"
# age = 18
# email = "csquaresa27gmail.com"
# password = "abc123"
# role = "moderator"
# banned = True
# email_verified = True

# if not user_name == "" and age >= 18:
#     print("Your username is not empty and you are and adult.")
# else:
#     print("Your username can't be empty and you must be atleast 18 yrs old to log in.")
    
# if len(password) >= 8 and password.count(" ") == 0:
#     print("Your password has been verified.")
# else:
#     print("Your password must be atleast 8 characters long and contain no spaces.")
    
# if "@" in email and email.endswith(".com"):
#     print("Your email has been accepted.")
# else:
#     print("Your email must contain '@' and end with '.com'")
    
# if isinstance(user_name,str) and user_name is not None and len(user_name) >= 5:
#     print("Your username is valid.")
# else:
#     print("Your username contains errors")
    
# if role.capitalize() == "Admin" or role.capitalize() == "Moderator" and not banned and email_verified:
#     print("You are an admin/moderator, not banned and have verified your email.")
# else:
#     print("You are not an admin/moderator, You might be banned or have not verified your email.")



# email_0 = "devon.brooks92@yahoo.com"
# email_1 = "pixelcraft_hub@proton.me"
# email_2 = "sarah.m.designs@icloud.com"
# email_3 = "nexuswalker88@fastmail.com"
# email_4 = "kaito.takahashi@zoho.com"
# email_5 = "nova_studio_hq@mail.com"
# email_6 = "j.patel.codes@gmx.net"
# email_7 = "echo_vibe404@tutanota.com"
# email_8 = "marcus.vance@aol.com"
# email_9 = "cyberpulse.io@yandex.com"

# domains = (".com",".org",".net")
# emails = [email_0, email_1, email_2, email_3, email_4, email_5, email_6, email_7, email_8, email_9]

# password_0 = "vbxKlpw892!"
# password_1 = "trelmokza45.."
# password_2 = "qwzRtyu?#"
# password_3 = "jklmnBvc78$"
# password_4 = "$$xzaQw!"
# password_5 = "!mkLpoiu."
# password_6 = "pQwerasdf9104,"
# password_7 = "842109M56hgfds"
# password_8 = "plmoknI9uyg2"
# password_9 = "zxcvbNmk@"

# passwords = [password_0, password_1, password_2, password_3, password_4, password_5, password_6, password_7, password_8, password_9]

# for l in zip(emails,passwords):
#     print(f"Email: {l[0]}\nPassword: {l[1]}\n")

#     print("Email Tests")
#     if l[0].strip() != "":
#         print("1. Is not empty.")
#         email_ver_1 = True
#         pass
#     else:
#         print("1. Email is empty.\n")
#         email_ver_1 = False
#         continue

#     if len(l[0]) < 255:
#         print("2. Email length is within range.")
#         email_ver_2 = True
#     else:
#         print("2. Email length is not within range.")
#         email_ver_2 = False
        
#     if l[0].count("@") == 1:
#        print("3. Email contains only one '@'.")
#        email_ver_3 = True
#     else:
#         print("3. Email must contain one '@'.")
#         email_ver_3 = False
        
#     if l[0].count(".") >= 1:
#         print("4. Email contains '.'.")
#         email_ver_4 = True
#     else:
#         print("4. Email doesn't contain '.'.")
#         email_ver_4 = False

#     if l[0].endswith(domains):
#         print("5. Valid email domain.")
#         email_ver_5 = True
#     else:
#         print("5. Invalid email domain.")
#         email_ver_5 = False
        
#     if l[0][0].isnumeric() or l[0][0].isalpha():
#         print("6. Starts with alpha or num.")
#         email_ver_6 = True
#     else:
#         print("6. Doesn't start with alpha or num.")
#         email_ver_6 = False
        
#     if l[0][-1].isnumeric() or l[0][-1].isalpha():
#         print("7. Ends with alpha or num.")
#         email_ver_7 = True
#     else:
#         print("7. Doesn't end with alpha or num.")
#         email_ver_7 = False
        
        
#     print("\nPassword Tests")
#     if l[1].strip() != "":
#         print("1. Password is not empty.")
#         password_ver_1 = True
#         pass
#     else:
#         print("1. Password is empty.\n")
#         password_ver_1 = False
#         continue

#     if len(l[1]) >= 8:
#         print("2. Password length is within range.")
#         password_ver_2 = True
#     else:
#         print("2. Password length is not within range.")
#         password_ver_2 = False
        
#     if l[1] != l[0]:
#         print("3. Is not same as email.")
#         password_ver_3 = True
#     else:
#         print("3. Is same as email.")
#         password_ver_3 = False
        
#     if l[1].count(" ") == 0:
#         print("4. No spaces found.")
#         password_ver_4 = True
#     else:
#         print("4. Spaces found.")
#         password_ver_4 = False
        
#     if l[1][0].isnumeric() or l[1][0].isalpha():
#         print("5. Starts with alpha or num.")
#         password_ver_5 = True
#     else:
#         print("5. Doesn't start with alpha or num.")
#         password_ver_5 = False
        
#     if l[1][-1].isnumeric() or l[1][-1].isalpha():
#         print("6. Ends with alpha or num.")
#         password_ver_6 = True
#     else:
#         print("6. Doesn't end with alpha or num.")
#         password_ver_6 = False
        
#     if any(char.isupper() for char in l[1]):
#         print("7. Contains atleast one uppercase.")
#         password_ver_7 = True
#     else:
#         print("7. Contains no one uppercase.")
#         password_ver_7 = False
        
#     if any(char.islower() for char in l[1]):
#         print("8. Contains atleast one uppercase.")
#         password_ver_8 = True
#     else:
#         print("8. Contains no lowercase.")
#         password_ver_8 = False
 
#     email_tests = [email_ver_1,email_ver_2,email_ver_3,email_ver_4,email_ver_5,email_ver_6,email_ver_7]
#     password_tests = [password_ver_1,password_ver_2,password_ver_3,password_ver_4,password_ver_5,password_ver_6,password_ver_7,password_ver_8]
    
#     if all(email_tests):
#         print("\nYour email meets our requirements.")
#     else:
#         print("\nYour email doesn't meet our requirements.")
        
#     if all(password_tests):
#         print("Your password meets our requirements.\n\n")
#     else:
#         print("Your password doen't meet our requirements.\n\n")


# for x in range(7,8):
#     for y in range(1,13):
#         print(f"{x} x {y} = {x*y}")

# x = "*"

# for y in range(7):
#     print(x * y)

# days = ["Sun", "Mon", "Tues", "Wed", "Thur", "Fri", "Sat"]

# for day in days:
#     if day == "Sun" or day == "Sat":
#         continue
#     print(day)

# file_list = [
#     "report.csv",
#     "data.xlsx",
#     "summary.docx",
#     "report.csv",
#     "data.csv"   
# ]

# for file in file_list:
#     if file_list.count(file) == 1:
#         print("All files are unique.")
#         break
#     else:
#         print(f"Duplicate found: {file}")
#         break

# tries = 0

# while tries < 3:
#     answer = input("Do you agree? (yes/no): ")
#     if answer == "yes":
#         print("Glad we are on the same page.")
#         break
#     else:
#         tries += 1
# else:
#     print("3 strikes you are out.")