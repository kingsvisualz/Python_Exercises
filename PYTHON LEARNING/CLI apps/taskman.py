tasks = []
active_tasks = False
day = ""
month = ""
year = ""

# num = 0
# end = len(tasks)


menu = """1. Create new task
2. View tasks
3. Change task status
4. View completed and pending tasks.
5. Exit application"""

while True:
    print(menu)
    print()
    option = input("Select a number to continue: ")
    while not option.isnumeric() or 1 > int(option) or int(option) > 5:
        print("Error: Invalid selection")
        option = input("Select a number to continue: ")

    if int(option) == 1:
        print("\nCreating a new task...")
        task_title = input("Enter title: ")
        while task_title.strip() == "":
            print("Error: You haven't entered anything.")
            task_title = input("Enter title: ")

        if not task_title.endswith("."):
            task_title = task_title.lstrip().rstrip().capitalize() + "."
        else:
            task_title = task_title.capitalize()

        while True:

            task_deadline = input("Enter deadline date(e.g. 31/12/26): ")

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
                    print("\nCmon bro, help me out here.. I'm just trying to do my job and feed my family but you're making it hard for me :(\n")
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
                print("Day must be between 1 and 31.")
                passes -= 1
            else:
                passes += 1

            if month < 1 or month > 12:
                print("Month must be between 1 and 12.")
                passes -= 1
            else:
                passes += 1

            if (len(str(year)) == 2 and ((year + 2000) < 2026)) or str(year) == "00":
                print("You can't select a year in the past.")
                passes -= 1
            elif (len(str(year)) == 4 and year < 2026) or str(year) == "0000":
                print("You can't select a year in the past.")
                passes -= 1
            elif len(str(year)) < 2 or len(str(year)) == 3 or len(str(year)) > 4:
                print("Cmon bro, help me out here.. I'm just trying to do my job and feed my family but you're making it hard for me :(")
                passes -= 1
            else:
                passes += 1

            if year == 2026 and month < 12:
                print("You can't select a month in the past.")
                passes -= 1
            else:
                passes += 1

            if year == 2026 and month == 12 and day < 23:
                print("You can't select a day in the past.")
                passes -= 1
            else:
                passes += 1

            if month == 2 and day > 29:
                print("February can't have more than 29 days.")
                passes -= 1
            else:
                passes += 1

            if month == 2 and day == 29 and not ((year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)):
                print(f"February {year} only has 28 days (not a leap year).")
                passes -= 1
            else:
                passes += 1

            if month in [4, 6, 9, 11] and day > 30:
                print("That month only has 30 days.")
                passes -= 1
            else:
                passes += 1
            
            if passes == 8:
                task_deadline = f"{day}|{month}|{year}"
                break
            else:
                print("\nLets try that again, Shall we?")
            
        task_status = "Pending"
        print()

        task_information = {
    "Task Title" : task_title,
    "Task Deadline" : task_deadline,
    "Task Status" : task_status
        }

        tasks.append(task_information)
        active_tasks = True

    elif int(option) == 2:
        if active_tasks:
            end = len(tasks)

            if end == 1:
                print(f"\nTask 1")
                print(f"\nTask Title: {tasks[0]["Task Title"]}")
                print(f"Task Deadline: {tasks[0]["Task Deadline"]}")
                print(f"Task Status: {tasks[0]["Task Status"]}\n")
                
            else:

                view = input(f"Select a task to view (1 - {end} or 'A' for all): ")

                while True:
                    counter = 0
                    if view.isnumeric() and (int(view) > 0 and int(view) < (end + 1)):
                        counter += 1

                    elif isinstance(view, str) and view.upper() == "A":
                        counter += 1

                    else:
                        counter -= 1

                    if counter < 1 or view.strip() == "":
                        print("Error: Invalid selection")
                        view = input(f"Select a task to view (1 - {end} or 'A' for all): ")
                    else:
                        break

                if view.upper() != "A":
                    num = int(view)

                    if len(tasks) >= num and isinstance(num,int):
                        print(f"\nTask {num}")
                        print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                        print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                        print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")

                else:
                    num = 1
                    for task in tasks:
                        print(f"\nTask {num}")
                        print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                        print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                        print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                        num += 1
    
        else:
            print("You have not created any tasks.\n")

    elif int(option) == 3:
        if active_tasks:
            print("Change task status...")

            end = len(tasks)

            if end == 1:
                print("You've created only one task and it will be modified.\n")
                num = 1
                tasks[num - 1]["Task Status"] = "Completed"
                print(f"\nTask {num}")
                print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")

            else:
                task_num = input(f"Enter the number of the task you have completed to change its status (1 - {end} or 'A' for all): ")

                while True:
                    counter = 0
                    if task_num.isnumeric() and (int(task_num) > 0 and int(task_num) < (end + 1)):
                        counter += 1

                    elif isinstance(task_num, str) and task_num.upper() == "A":
                        counter += 1

                    else:
                        counter -= 1

                    if counter < 1 or task_num.strip() == "":
                        print("Error: Invalid selection")
                        task_num = input(f"Enter the number of the task you have completed to change its status (1 - {end} or 'A' for all): ")
                    else:
                        break

                if task_num.upper() != "A":
                    num = int(task_num)

                    if len(tasks) >= num and isinstance(num,int):

                        tasks[num - 1]["Task Status"] = "Completed"
                        print(f"\nTask {num}")
                        print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                        print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                        print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")

                else:
                    num = 1
                    for task in tasks:
                        tasks[num - 1]["Task Status"] = "Completed"
                        print(f"\nTask {num}")
                        print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                        print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                        print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                        num += 1

        else:
            print("You have not created any tasks.\n")

    elif int(option) == 4:
        if active_tasks:
            num = 1
            print("\nCompleted Tasks")
            for task in tasks:
                if tasks[num - 1]["Task Status"] == "Pending":
                    num += 1
                    continue
                print(f"Task {num}")
                print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                num += 1

            num = 1
            print("\nPending Tasks")
            for task in tasks:
                if tasks[num - 1]["Task Status"] == "Completed":
                    num += 1
                    continue
                print(f"Task {num}")
                print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                num += 1
        else:
            print("You have not created any tasks.\n")

    else:
        print("Closing software...")
        break
