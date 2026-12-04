principal = input("Enter the principal: ")
while not principal.replace(".","","1").strip("-","1").isdigit():
    print("Invalid input: Principal must be a numeral.")
    principal = input("Enter the principal: ")
principal = float(principal)
while principal < 0:
    print("Principal can't be less than zero.")
    principal = float(input("Enter the principal: "))
    

rate = input("Enter the rate: ")
while not rate.replace(".","","1").strip("-","1").isdigit():
    print("Invalid input: Rate must be a numeral.")
    rate = input("Enter the rate: ")
rate = float(rate)
while rate < 0:
    print("Rate can't be less than zero.")
    rate = float(input("Enter the rate: "))

time = input("Enter the time in years.")
while not time.replace(".","","1").strip("-","1").isdigit():
    print("Invalid input: Time must be a numeral.")
    time = input("Enter the time in years.")
time = float(time)
while time <= 0:
    print("Time can't be equal to or less than zero.")
    time = float(input("Enter the time in years."))
    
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