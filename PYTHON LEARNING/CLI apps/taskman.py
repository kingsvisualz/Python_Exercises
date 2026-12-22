tasks = []
active_tasks = False
num = 0
end = len(tasks)

menu = """1. Create new task
2. View tasks
3. Change task status
4. View completed and pending tasks.
5. Exit application"""

tomorrow_values = [
    "24",
    "tomorrow",
    "tmrw",
    "tmr",
    "tom",
    "2moro",
    "2mrw",
    "next day",
    "the next day",
    "following day",
    "the following day",
    "day after today",
    "in a day",
    "in 1 day",
    "in one day"
]

today_values = [
    "hour",
    "minute",
    "second",
    "today",
    "2day",
    "tdy",
    "this day",
    "current day",
    "present day",
    "now",
    "right now",
    "as of today",
    "on this day"
]

next_month_values = [
    "month",
    "next month",
    "nxt month",
    "nxt mth",
    "following month",
    "the following month",
    "coming month",
    "the coming month",
    "upcoming month",
    "month after this",
    "month from now",
    "in a month",
    "in 1 month",
    "in one month"
]

next_year_values = [
    "yr",
    "year",
    "next year",
    "nxt year",
    "nxt yr",
    "following year",
    "the following year",
    "coming year",
    "the coming year",
    "upcoming year",
    "year after this",
    "year from now",
    "in a year",
    "in 1 year",
    "in one year"
]

next_week_values = [
    "wk",
    "week",
    "next week",
    "nxt week",
    "nxt wk",
    "following week",
    "the following week",
    "coming week",
    "the coming week",
    "upcoming week",
    "week after this",
    "week from now",
    "in a week",
    "in 1 week",
    "in one week",
    "in 7 days",
    "in seven days"
]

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
            task_title = task_title.lstrip().rstrip() + "."

        task_deadline = input("Enter deadline: ")
        while task_deadline.strip() == "":
            print("Error: You haven't entered anything.")
            task_deadline = input("Enter deadline: ")

        if task_deadline.lower() in tomorrow_values:
            task_deadline = "Tomorrow."
        elif task_deadline.lower() in today_values:
            task_deadline = "Today."
        elif task_deadline.lower() in next_week_values:
            task_deadline = "Next week."
        elif task_deadline.lower() in next_month_values:
            task_deadline = "Next month."
        elif task_deadline.lower() in next_year_values:
            task_deadline = "Next year."
        else:
            if not task_deadline.endswith("."):
                task_deadline = task_deadline.lstrip().rstrip() + "."
            else:
                task_deadline = task_deadline.lstrip().rstrip()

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

                if view.isnumeric():
                    while int(view) < 1 or int(view) > end:
                        print("Error: Invalid selection")
                        view = input(f"Select a task to view (1 - {end} or 'A' for all): ")

                elif view.isalpha():
                    while view.upper() != "A":
                        print("Error: Invalid selection")
                        view = input(f"Select a task to view (1 - {end} or 'A' for all): ")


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
            print("You have not created any tasks.")

    elif int(option) == 3:
        if active_tasks:
            print("Change task status...")

            end = len(tasks)

            task_num = input(f"Enter the number of the task you have completed to change its status (1 - {end} or 'A' for all): ")

            if task_num.isnumeric():
                while int(task_num) < 1 or int(task_num) > end:
                    print("Error: Invalid selection")
                    task_num = input(f"Enter the number of the task you have completed to change its status (1 - {end} or 'A' for all): ")

            elif task_num.isalpha():
                while task_num.upper() != "A":
                    print("Error: Invalid selection")
                    task_num = input(f"Enter the number of the task you have completed to change its status (1 - {end} or 'A' for all): ")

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
            print("You have not created any tasks.")

    elif int(option) == 4:
        if active_tasks:
            num = 1
            for task in tasks:
                if tasks[num - 1]["Task status"] == "Pending":
                    continue
                print("Completed Tasks")
                print(f"\nTask {num}")
                print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                num += 1

            num = 1
            for task in tasks:
                if tasks[num - 1]["Task status"] == "Completed":
                    continue
                print("Pending Tasks")
                print(f"\nTask {num}")
                print(f"Task Title: {tasks[num - 1]["Task Title"]}")
                print(f"Task Deadline: {tasks[num - 1]["Task Deadline"]}")
                print(f"Task Status: {tasks[num - 1]["Task Status"]}\n")
                num += 1
        else:
            print("You have not created any tasks.")

    else:
        print("Closing software...")
        break