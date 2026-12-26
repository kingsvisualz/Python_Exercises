import time

from taskman import option
from taskman import task_title
from taskman import tasks
from taskman import cre_tasks
from taskman import num
from taskman import end
from taskman import day
from taskman import month
from taskman import year

while True:
    if int(option) == 3:
        print("\nModify a task...")

        sec = input(f"Which task would you like to modify (1 - {end}): ")

        while not sec.isnumeric() or int(sec) < 1 or int(sec) > end or sec.strip() == "":
            print("Error: Invalid input.")
        sec = int(sec)

        time.sleep(0.3)
        task_title = input("Enter title: ")

        if task_title.strip() == "":
            task_title = tasks[sec]["Task Title"]
        else:
            if not task_title.endswith("."):
                task_title = task_title.lstrip().rstrip().capitalize() + "."
            else:
                task_title = task_title.capitalize()

        time.sleep(0.3)
        task_deadline = input("Enter deadline date(e.g. 31/12/26): ")

        if task_deadline.strip() == "":
            task_deadline = tasks[sec]["Task Deadline"]
        else:
            while True:
                time.sleep(0.3)

                while True:

                    skip = 0
                    if (task_deadline.strip() != "" or task_deadline.replace("/","") != "" or task_deadline.replace("||","") != "" or task_deadline.replace("-", "") != ""):
                        skip += 1
                    else:
                        skip -= 1
                        
                    if task_deadline.replace("/","").isdigit() or task_deadline.replace("||","").isdigit() or task_deadline.replace("-", "").isdigit():
                        skip += 1
                    else:
                        skip -= 1

                    checks = 0
                    if task_deadline.count("/") == 2 and "//" not in task_deadline and not task_deadline.startswith("/") and not task_deadline.endswith("/"):
                        day, month, year = task_deadline.split("/")
                        checks += 1
                    elif task_deadline.count("-") == 2 and "--" not in task_deadline and not task_deadline.startswith("-") and not task_deadline.endswith("-"):
                        day, month, year = task_deadline.split("-")
                        checks += 1
                    elif task_deadline.count("||") == 2 and "||||" not in task_deadline and not task_deadline.startswith("|") and not task_deadline.endswith("|"):
                        day, month, year = task_deadline.split("||")
                        checks += 1
                    else:
                        checks -= 1
                    
                    if len(str(year)) == 2 and str(year) == "00":
                        checks -= 1
                    elif len(str(year)) == 4 and str(year) == "0000":
                        checks -= 1

                    if skip < 2 or checks < 1:
                        print("\nCmon bro, help me out here..")
                        time.sleep(0.3)
                        print("I'm just trying to do my job and feed my family but you're making it hard for me. Let's try this again..\n")
                        time.sleep(0.2)
                        task_deadline = input("Enter deadline date(e.g. 31/12/26): ")
                    else:
                        break

                day = int(day)
                month = int(month)
                if len(str(year)) == 2:
                    year = int(year) + 2000
                else:
                    year = int(year)
                passes = 0

                if day < 1 or day > 31:
                    time.sleep(0.2)
                    print("Day must be between 1 and 31.")
                    passes -= 1
                else:
                    passes += 1

                if month < 1 or month > 12:
                    time.sleep(0.2)
                    print("Month must be between 1 and 12.")
                    passes -= 1
                else:
                    passes += 1

                if (len(str(year)) == 2 and ((year + 2000) < 2026)) or str(year) == "00":
                    time.sleep(0.2)
                    print("You can't select a year in the past.")
                    passes -= 1
                elif (len(str(year)) == 4 and year < 2026) or str(year) == "0000":
                    time.sleep(0.2)
                    print("You can't select a year in the past.")
                    passes -= 1
                elif len(str(year)) < 2 or len(str(year)) == 3 or len(str(year)) > 4:
                    print("\nCmon bro, help me out here..")
                    time.sleep(0.3)
                    print("I'm just trying to do my job and feed my family but you're making it hard for me. Let's try this again..\n")
                    time.sleep(0.2)
                    task_deadline = input("Enter deadline date(e.g. 31/12/26): ")
                    passes -= 1
                else:
                    passes += 1

                if year == 2026 and month < 12:
                    time.sleep(0.2)
                    print("You can't select a month in the past.")
                    passes -= 1
                else:
                    passes += 1

                if year == 2026 and month == 12 and day < 23:
                    time.sleep(0.2)
                    print("You can't select a day in the past.")
                    passes -= 1
                else:
                    passes += 1

                if month == 2 and day > 29:
                    time.sleep(0.2)
                    print("February can't have more than 29 days.")
                    passes -= 1
                else:
                    passes += 1

                if month == 2 and day == 29 and not ((year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)):
                    time.sleep(0.2)
                    print(f"February {year} only has 28 days (not a leap year).")
                    passes -= 1
                else:
                    passes += 1

                if month in [4, 6, 9, 11] and day > 30:
                    time.sleep(0.2)
                    print("That month only has 30 days.")
                    passes -= 1
                else:
                    passes += 1
                
                if passes == 8:
                    task_deadline = f"{day}|{month}|{year}"
                    break
                else:
                    time.sleep(0.2)
                    print("\nLets try that again, Shall we?\n")
                    task_deadline = input("Enter deadline date(e.g. 31/12/26): ")

        if task_status.strip() == "":
            task_status = tasks[sec]["Task Status"]
        else:
            task_status = "Pending"
        print()

        task_information = {
    "Task Title" : task_title,
    "Task Deadline" : task_deadline,
    "Task Status" : task_status
        }

        tasks.insert(sec,task_information)
        tasks.remove(sec)
        cre_tasks += 1
        print(f"Task {num} has been modified :)")
        time.sleep(0.3)
        if cre_tasks >= 3:
            print("Amazing: Keep it up bro.\n")
        else:
            print("Go ahead and create another.\n")
        active_tasks = True
