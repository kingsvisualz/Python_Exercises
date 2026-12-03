principal = input("Enter the principal: ")

while principal.isalpha():
    print("Principal value must be a numeral.")
    principal = input("Enter the principal value: ")
while principal.strip() == "":
    print("Principal can't be empty.")
    principal = input("Enter the principal value: ")
principal = float(principal)
while principal < 0:
    print("Principal must be greater than 0.")
    principal = float(input("Enter the principal value."))

rate = input("Enter the rate: ")
while rate.strip() == "":
    print("Rate can't be empty.")
    rate = input("Enter the rate: ")
while rate.isalpha():
    print("Rate value must be a numeral.")
    rate = input("Enter the rate: ")
rate = float(rate)
while rate < 0:
    print("Rate can't be less than 0.")
    rate = float(input("Enter the rate value."))

time = input("Enter the time in years: ")
while time.strip() == "":
    print("Time can't be empty.")
    time = input("Enter the time in years: ")
while time.isalpha():
    print("Time must be a numeral.")
    time = input("Enter the time in years: ")
time = float(time)
while time < 0:
    print("Time must be greater than 0.")
    time = float(input("Enter the time in years."))

# amount = principal * ((1 + (rate/100))**time)
# cmpndinterest = principal * (((1 + (rate/100))**time)-1)

# print(f"""
# ===================================================
#             COMPOUND INTEREST CALCULATOR
# ===================================================
# \nPrincipal: ${principal:,.2f}
# Rate: {rate}%
# Time: {time} year(s)
# Amount: ${amount:,.2f}
# Interest: ${cmpndinterest:,.2f}\n
# ===================================================
#             COMPOUND INTEREST CALCULATOR
# ===================================================
# """)