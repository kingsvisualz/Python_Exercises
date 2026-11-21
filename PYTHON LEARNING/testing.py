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

#Chiagoziem Method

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

# online_query = (input("Are you online? (Y/N)"))

# if online_query == "Y":
#     print("The user is online.")
# else:
#     print("The user is offline.")

online_query = (input("Are you online? (Y/N)"))
if online_query == "Y":
    print("Online")
elif online_query == "N":
    print("Offline")
else:
    print("Answer Y or N")
