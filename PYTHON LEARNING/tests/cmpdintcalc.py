principal = input("Enter the principal value: ")
while True:
    if principal.strip() == "" or principal.count(".") > 1 or principal.count("-") >= 1 or principal.isalpha() or principal.strip() in [".","-"] or principal.count(" ") >= 1 :
        print("Error: Invalid input.")
        principal = input("Enter the principal value: ")
    else:
        break
principal = float(principal)

rate = input("Enter the interest rate value: ")
while True:
    if rate.strip() == "" or rate.count(".") > 1 or rate.count("-") >= 1 or rate.isalpha() or rate.strip() in [".","-"] or rate.count(" ") >= 1:
        print("Error: Invalid input.")
        rate = input("Enter the rate value: ")
    else:
        break
rate = float(rate)

time = input("Enter the time in years: ")
while True:
    if time.strip() == "" or time.count(".") > 1 or time.count("-") >= 1 or time.isalpha() or time.strip() in [".","-"] or time.count(" ") >= 1 or float(time) <= 0:
        print("Error: Invalid input.")
        time = input("Enter the time in years: ")
    else:
        break
time = float(time)

amount = principal * ((1 + (rate/100))**time)
cmpndinterest = principal * (((1 + (rate/100))**time)-1)

print(f"""
===================================================
            COMPOUND INTEREST CALCULATOR
===================================================
\nPrincipal: ${principal:,.2f}
Rate: {rate}%
Time: {time} year(s)
Amount: ${amount:,.2f}
Interest: ${cmpndinterest:,.2f}\n
===================================================
            COMPOUND INTEREST CALCULATOR
===================================================
""")