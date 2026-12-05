import time

time_down = 20

for x in range(time_down, 0, -1):
    secs = int(x % 60)
    min = int(x / 60) % 60
    hrs = int(x / 3600)
    print(f"{hrs:02}:{min:02}:{secs:02}")
time.sleep(x,2)

print("It took you so long, Damn!")