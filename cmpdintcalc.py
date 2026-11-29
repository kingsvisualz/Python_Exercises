principal = float(input("Enter the principal: "))

while principal < 0:
    print("Principal can't be lesser than 0.")
    principal = float(input("Enter the principal: "))

rate = float(input("Enter the rate of interest: "))

while rate < 0:
    print("Rate can't be lesser than 0.")
    rate = float(input("Enter the rate of interest: "))

time = int(input("Enter the time in years: "))

while time <= 0:
    print("Time must be greater than 0.")
    time = int(input("Enter the time in years: "))

amount = principal * ((1 + (rate/100))**time)

print(f"""Principal: ${principal:,.2f}
Rate: {rate}%
Time: {time} year(s)
Amount: ${amount:,.2f}""")