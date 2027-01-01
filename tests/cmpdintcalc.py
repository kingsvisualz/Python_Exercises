principal = input("Enter the principal value: ")
while True:
    if not principal.replace(".","",1).isdigit():
        print("Error: Invalid input.")
        principal = input("Enter the principal value: ")
    else:
        break
principal = float(principal)

rate = input("Enter the interest rate value: ")
while True:
    if not rate.replace(".","",1).isdigit():
        print("Error: Invalid input.")
        rate = input("Enter the rate value: ")
    else:
        break
rate = float(rate)

time = input("Enter the time in years: ")
while True:
    if not time.replace(".","",1).isdigit() or float(time) <= 0:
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