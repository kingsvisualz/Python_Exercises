import time
# Project Challenge: Simple ATM Simulator

balance = 0
header = """
┌=================================================┐
│                SIMPLE ATM SIMULATOR             │
└=================================================┘"""
menu = """
┌=================================================┐
│                    MAIN MENU                    │
└=================================================┘
┌=======================┐ ┌=======================┐
│ [1] CHECK BALANCE     │ │ [2] DEPOSIT FUNDS     │
└=======================┘ └=======================┘
┌=======================┐ ┌=======================┐
│ [3] WITHDRAW FUNDS    │ │ [4] VIEW TRANSACTIONS │
└=======================┘ └=======================┘
┌=================================================┐
│                  [5] EXIT APP                   │
└=================================================┘
"""
tries = 0
password = 1234
transaction_history = []

print(header)
while tries < 4:
    passcode = input("\nEnter your four digit passcode: ")
    while passcode != str(password):
        print("Wrong passcode, Try again.")
        tries += 1
        if tries == 3:
            print("Maximum tries reached, Try again later.")
            break
        else:
            passcode = input("Enter your four digit passcode: ")
    
    while passcode == str(password):
        print(menu)
        time.sleep(1)
        
        selection = input("Select an option to continue: ")
        while not selection.isnumeric() or (int(selection) < 1 or int(selection) > 5):
            print("Invalid input.")
            selection = input("Select an option to continue: ")
        
        if int(selection) == 1:
            if balance == 0:
                print(f"You are currently broke, I'm afraid.")
                time.sleep(0.5)
                print(f"Balance: ${balance}")
                time.sleep(1)
            else:    
                print(f"Your current account balance is ${balance:,.2f}")
                time.sleep(1)
            
        elif int(selection) == 2:
            print("Deposit money...")
            time.sleep(0.5)
            deposit = input("How much would you like to deposit: ")
            while not deposit.replace(".","",1).isnumeric() or float(deposit) <= 0 or deposit.startswith("."):
                time.sleep(0.2)
                print("Invalid input: You can't deposit anything less than $1.")
                time.sleep(0.2)
                deposit = input("How much would you like to deposit: ")
            else:
                balance += float(deposit)
                dremark = f"You deposited ${float(deposit):,.2f}."
                transaction_history.append(dremark)
                print(f"You just deposited ${float(deposit):,.2f}\nYour new balance is {float(balance):,.2f}")
                time.sleep(1)

        elif int(selection) == 3:
            print("Withdraw money...")
            time.sleep(0.5)
            if balance <= 0:
                print("You're apparently broke, I'm afraid.")
                time.sleep(0.5)
                print("You can get a job and deposit money :)")
                time.sleep(1)
            else:
                withdraw = input("How much would you like to withdraw: ")
                while not withdraw.replace(".","",1).isnumeric() or (float(withdraw) <= 0 or float(withdraw) > balance) or withdraw.startswith("."):
                    time.sleep(0.2)
                    print("Invalid input: You can't withdraw an amount you don't have or an amount less than or equal to zero")
                    time.sleep(0.2)
                    withdraw = input("How much would you like to withdraw: ")
                else:
                    balance -= float(withdraw)
                    wremark = f"You withdrew ${float(withdraw):,.2f}."
                    transaction_history.append(wremark)
                    print(f"You just withdrew ${float(withdraw):,.2f}\nYour new balance is ${float(balance):,.2f}")
                    time.sleep(1)
         
        elif int(selection) == 4:
            print("View Transactions...")
            time.sleep(0.5)
            if transaction_history != []:
                for i, transaction in enumerate(transaction_history, start=1):
                    print(f"{i}. {transaction}")
                print()
            else:
                print("You haven't made any transactions.")
        
        else:
            print("Thank you for banking with us")
            break
    break