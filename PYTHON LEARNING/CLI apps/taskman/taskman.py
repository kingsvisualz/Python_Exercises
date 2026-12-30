import time; from datetime import date; import json

file_path = r"/home/cosark/Desktop/kingsvisualzpython/PYTHON_EXERCISES/PYTHON LEARNING/CLI apps/taskman/tasks.json"

tasks = []
active_tasks = False
cre_tasks = 0

todays_date = date.today()
today = [todays_date.year, todays_date.month, todays_date.day]

day = ""
month = ""
year = ""

try:
    with open(file_path, "r") as file:
        tasks = json.load(file)
        active_tasks = True if len(tasks) >= 1 else False
        cre_tasks = len(tasks)
except (FileNotFoundError, json.JSONDecodeError):
    tasks = []
    active_tasks = False
    cre_tasks = 0

    todays_date = date.today()
    today = [todays_date.year, todays_date.month, todays_date.day]

    day = ""
    month = ""
    year = ""

menu = """1. Create new task
2. View tasks
3. Modify tasks
4. View completed and pending tasks
5. Delete tasks
6. Exit application"""

while True:

    time.sleep(1)
    print(menu)
    print()
    time.sleep(0.5)
    option = input("Select a number to continue: ")

    while not option.strip().isdecimal() or 1 > int(option.strip()) or int(option.strip()) > 6:
        print("Error: Invalid selection")
        time.sleep(0.2)
        option = input("Select a number to continue: ")

    if int(option) == 1:
        print("\nCreating a new task...")
        time.sleep(0.3)
        task_title = input("Enter title: ")
        while task_title.strip() == "":
            print("Error: You haven't entered anything.\n")
            task_title = input("Enter title: ")

        if not task_title.endswith("."):
            task_title = task_title.lstrip().rstrip().capitalize() + "."
        else:
            task_title = task_title.capitalize()

        while True:
            time.sleep(0.3)
            task_deadline = input("Enter deadline date(e.g. 31/12/26): ")
            print()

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

            if (len(str(year)) == 2 and ((year + 2000) < todays_date.year)) or str(year) == "00":
                time.sleep(0.2)
                print("You can't select a year in the past.")
                passes -= 1
            elif (len(str(year)) == 4 and year < todays_date.year) or str(year) == "0000":
                time.sleep(0.2)
                print("You can't select a year in the past.")
                passes -= 1
            elif len(str(year)) < 2 or len(str(year)) == 3 or len(str(year)) > 4:
                print("\nCmon bro, help me out here..")
                time.sleep(0.3)
                print("I'm just trying to do my job and feed my family but you're making it hard for me. Let's try this again..\n")
                time.sleep(0.2)
                passes -= 1
            else:
                passes += 1

            if year == todays_date.year and month < todays_date.month:
                time.sleep(0.2)
                print("You can't select a month in the past.")
                passes -= 1
            else:
                passes += 1

            if [year, month, day] < today:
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
                print("Lets try that again, Shall we?\n")
            
        task_status = "Pending"

        task_information = {
    "Task Title" : task_title,
    "Task Deadline" : task_deadline,
    "Task Status" : task_status
        }

        tasks.append(task_information)
        cre_tasks += 1
        with open(file_path, "w") as file:
            json.dump(tasks, file, indent=3)
        print("New task has been created :)")
        time.sleep(0.3)
        if cre_tasks >= 3:
            print("Amazing: Keep it up bro.\n")
        else:
            print("Go ahead and create another.\n")
        active_tasks = True

    elif int(option) == 2:
        if active_tasks:
            end = len(tasks)
            if end == 1:
                print(f"\nTask 1")
                time.sleep(0.3)
                print(f"\nTask Title: {tasks[0]["Task Title"]}")
                time.sleep(0.3)
                print(f"Task Deadline: {tasks[0]["Task Deadline"]}")
                time.sleep(0.3)
                print(f"Task Status: {tasks[0]["Task Status"]}\n")  
            else:
                view = input(f"Select a task to view (1 - {end} or 'A' for all): ")

                while True:
                    counter = 0
                    if view.isdecimal() and (int(view) > 0 and int(view) < (end + 1)):
                        counter += 1
                    elif isinstance(view, str) and view.upper() == "A":
                        counter += 1
                    else:
                        counter -= 1

                    if counter < 1 or view.strip() == "":
                        print("Error: Invalid selection")
                        time.sleep(0.3)
                        view = input(f"\nSelect a task to view (1 - {end} or 'A' for all): ")
                    else:
                        break

                if view.upper() != "A":
                    num = int(view)
                    if len(tasks) >= num and isinstance(num,int):
                        print(f"\nTask {num}")
                        time.sleep(0.3)
                        print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                        time.sleep(0.3)
                        print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                        time.sleep(0.3)
                        print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                else:
                    num = 1
                    print()
                    for task in tasks:
                        print(f"Task {num}")
                        time.sleep(0.3)
                        print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                        time.sleep(0.3)
                        print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                        time.sleep(0.3)
                        print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                        num += 1
        else:
            print("\nYou have not created any tasks.\n")

    elif int(option) == 3:
        if active_tasks:
            print("\nModify a task...")
            end = len(tasks)

            if end == 1:
                sec = 1

                time.sleep(0.3)
                task_title = input("Enter title: ")

                if task_title.strip() == "":
                    task_title = tasks[sec - 1]["Task Title"]
                else:
                    if not task_title.endswith("."):
                        task_title = task_title.lstrip().rstrip().capitalize() + "."
                    else:
                        task_title = task_title.capitalize()

                time.sleep(0.3)
                task_deadline = input("Enter deadline date(e.g. 31/12/26): ")

                if task_deadline.strip() == "":
                    task_deadline = tasks[sec - 1]["Task Deadline"]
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

                        if (len(str(year)) == 2 and ((year + 2000) < todays_date.year)) or str(year) == "00":
                            time.sleep(0.2)
                            print("You can't select a year in the past.")
                            passes -= 1
                        elif (len(str(year)) == 4 and year < todays_date.year) or str(year) == "0000":
                            time.sleep(0.2)
                            print("You can't select a year in the past.")
                            passes -= 1
                        elif len(str(year)) < 2 or len(str(year)) == 3 or len(str(year)) > 4:
                            print("\nCmon bro, help me out here..")
                            time.sleep(0.3)
                            print("I'm just trying to do my job and feed my family but you're making it hard for me. Let's try this again..\n")
                            time.sleep(0.2)
                            passes -= 1
                        else:
                            passes += 1

                        if year == todays_date.year and month < todays_date.month:
                            time.sleep(0.2)
                            print("You can't select a month in the past.")
                            passes -= 1
                        else:
                            passes += 1

                        if [year, month, day] < today:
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
                            print("Lets try that again, Shall we?\n")

                task_status = input("Enter the status ('C' for completed) or ('P' for pending): ").upper()

                while task_status not in ["C", "P", ""]:
                    print("Invalid input bro")
                    task_status = input("Enter the status ('C' for completed) or ('P' for pending): ").upper()
                    
                if task_status.strip() == "":
                    task_status = tasks[sec - 1]["Task Status"]
                elif task_status == "C":
                    task_status = "Completed"
                else:
                    task_status = "Pending"
                print()

                task_information = {
            "Task Title" : task_title,
            "Task Deadline" : task_deadline,
            "Task Status" : task_status
                }

                tasks[sec - 1] = task_information
                with open(file_path, "w") as file:
                    json.dump(tasks, file, indent=3)
                cre_tasks += 1
                print(f"Task {sec} has been modified :)")
                time.sleep(0.3)
                print("Go ahead and create another.\n")
                active_tasks = True
            else:

                sec = input(f"Which task would you like to modify (1 - {end}): ")

                while not sec.isdecimal() or int(sec) < 1 or int(sec) > end or sec.strip() == "":
                    print("Error: Invalid input.")
                    sec = input(f"Which task would you like to modify (1 - {end}): ")
                sec = int(sec)

                time.sleep(0.3)
                task_title = input("Enter title: ")

                if task_title.strip() == "":
                    task_title = tasks[sec - 1]["Task Title"]
                else:
                    if not task_title.endswith("."):
                        task_title = task_title.lstrip().rstrip().capitalize() + "."
                    else:
                        task_title = task_title.capitalize()

                time.sleep(0.3)
                task_deadline = input("Enter deadline date(e.g. 31/12/26): ")

                if task_deadline.strip() == "":
                    task_deadline = tasks[sec - 1]["Task Deadline"]
                else:
                    while True:
                        time.sleep(0.3)
                        print()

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

                        if (len(str(year)) == 2 and ((year + 2000) < todays_date.year)) or str(year) == "00":
                            time.sleep(0.2)
                            print("You can't select a year in the past.")
                            passes -= 1
                        elif (len(str(year)) == 4 and year < todays_date.year) or str(year) == "0000":
                            time.sleep(0.2)
                            print("You can't select a year in the past.")
                            passes -= 1
                        elif len(str(year)) < 2 or len(str(year)) == 3 or len(str(year)) > 4:
                            print("\nCmon bro, help me out here..")
                            time.sleep(0.3)
                            print("I'm just trying to do my job and feed my family but you're making it hard for me. Let's try this again..\n")
                            time.sleep(0.2)
                            passes -= 1
                        else:
                            passes += 1

                        if year == todays_date.year and month < todays_date.month:
                            time.sleep(0.2)
                            print("You can't select a month in the past.")
                            passes -= 1
                        else:
                            passes += 1

                        if [year, month, day] < today:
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
                            print("Lets try that again, Shall we?\n")

                task_status = input("Enter the status ('C' for completed) or ('P' for pending): ").upper()

                while task_status not in ["C", "P", ""]:
                    print("Invalid input bro")
                    task_status = input("Enter the status ('C' for completed) or ('P' for pending): ").upper()
                    
                if task_status.strip() == "":
                    task_status = tasks[sec - 1]["Task Status"]
                elif task_status == "C":
                    task_status = "Completed"
                else:
                    task_status = "Pending"
                print()

                task_information = {
            "Task Title" : task_title,
            "Task Deadline" : task_deadline,
            "Task Status" : task_status
                }

                tasks[sec - 1] = task_information
                with open(file_path, "w") as file:
                    json.dump(tasks, file, indent=3)
                cre_tasks += 1
                print(f"Task {sec} has been modified :)")
                time.sleep(0.3)
                if cre_tasks >= 3:
                    print("Amazing: Keep it up bro.\n")
                else:
                    print("Go ahead and create another.\n")
                active_tasks = True
        else:
            print("\nYou have not created any tasks.\n")

    elif int(option) == 4:
        if active_tasks:
            num = 1
            print("\nCompleted Tasks")
            for task in tasks:
                if tasks[num - 1]["Task Status"] == "Pending":
                    num += 1
                    continue
                print(f"Task {num}")
                time.sleep(0.3)
                print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                time.sleep(0.3)
                print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                time.sleep(0.3)
                print(f"Task Status: {tasks[num - 1]["Task Status"]}")
                num += 1

            num = 1
            print("\nPending Tasks")
            for task in tasks:
                if tasks[num - 1]["Task Status"] == "Completed":
                    num += 1
                    continue
                print(f"Task {num}")
                time.sleep(0.3)
                print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                time.sleep(0.3)
                print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                time.sleep(0.3)
                print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                num += 1
        else:
            print("\nYou have not created any tasks.\n")

    elif int(option) == 5:
        if active_tasks:
            print("Delete tasks...")
            end = len(tasks)

            if end == 1:
                selection = input("You've created only one task and it will be deleted. ('Y' to confirm 'N' to cancel): ").upper()

                while selection not in ["Y", "N"]:
                    print("You haven't selected any option")
                    time.sleep(0.2)
                    selection = input("\nYou've created only one task and it will be deleted. ('Y' to confirm 'N' to cancel): ").upper()

                if selection == "Y":
                    num = 1
                    print(f"\nTask {num} has been deleted.\n")
                    tasks.pop(num - 1)
                    with open(file_path, "w") as file:
                        json.dump(tasks, file, indent=3)
                    if len(tasks) < 1:
                        active_tasks = False
                    else:
                        active_tasks = True
                else:
                    print("\nCool decision.\n")
            else:
                choice = input("This will delete selected tasks ('Y' to proceed or 'N' to cancel): ").upper()

                while choice not in ["Y", "N"]:
                    print("Invalid selection: Try again.")
                    time.sleep(0.2)
                    choice = input("\nThis will delete selected tasks ('Y' to proceed or 'N' to cancel): ").upper()
                    
                if choice == "Y":
                    selection = input(f"\nSelect a task from (1 - {end}) and it will be deleted ('A' to delete all): ")
                        
                    while True:
                        counter = 0
                        if selection.isdecimal() and (int(selection) > 0 and int(selection) < (end + 1)):
                            counter += 1
                        elif selection.upper() == "A":
                            counter += 1
                        else:
                            counter -= 1

                        if counter != 1 or selection.strip() == "":
                            print("Error: Invalid selection")
                            time.sleep(0.2)
                            selection = input(f"\nSelect a task from (1 - {end}) and it will be deleted ('A' to delete all): ")
                        else:
                            break

                    if selection.upper() != "A":
                        num = int(selection)
                        if len(tasks) >= num and isinstance(num,int):
                            print(f"\nTask {num} has been deleted.\n")
                            tasks.pop(num - 1)
                        with open(file_path, "w") as file:
                            json.dump(tasks, file, indent=3)
                            if len(tasks) < 1:
                                active_tasks = False
                            else:
                                active_tasks = True
                    else:
                        print("\nAll Tasks have been deleted.\n")
                        tasks.clear()
                        with open(file_path, "w") as file:
                            json.dump(tasks, file, indent=3)
                        active_tasks = False
                else:
                    print("\nCool decision.\n")
        else:
            print("\nYou have not created any tasks.\n")

    else:
        if not active_tasks:
            remark = input("Bro you didn't even use the app so this will take a while, press 'q' to cancel").upper()

            if remark != 'Q':
                print("\nClosing software: Sit tight cos You asked for it.\n")
                bars = f"[{"█" * 37}]"
                for bar in bars:
                    time.sleep(0.6)
                    print(bar, end= "")
                with open(file_path, "w") as file:
                    json.dump(tasks, file, indent=3)
                break
            else:
                print("Good choice.\n\n")

        elif cre_tasks >= 3:
            print("Thank you for working with us :)")
            print("\nClosing software")
            bars = f"[{"█" * 37}]"
            for bar in bars:
                time.sleep(0.1)
                print(bar, end= "")
            with open(file_path, "w") as file:
                json.dump(tasks, file, indent=3)
            break

        else:
            print("Fair enough")
            print("\nClosing software")
            bars = f"[{"█" * 37}]"
            for bar in bars:
                time.sleep(0.3)
                print(bar, end= "")
            with open(file_path, "w") as file:
                json.dump(tasks, file, indent=3)
            break