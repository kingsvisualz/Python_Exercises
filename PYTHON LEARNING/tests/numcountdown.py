import time
timer = int(input("Enter your duration in secs: "))
for x in reversed(range(1,(timer+1))):
    time.sleep(1)
    print(x)
print("TIME'S UP!")