import time
print("""
-----------------------------------------------------
        Kings Visualz — Creator Command Centre
-----------------------------------------------------
      Turn ideas into reality. Let's get to work!
""")
menu = """
Main Menu
1. Create a new file.
2. View available files.
3. Change file details.
4. Delete files.
5. Exit application.
"""
title = None
platform = None
content_category = None
content_status = None
session = False
folder_info = {}
folders = []
folders_lenght = int(0)

while True:
    time.sleep(1)
    print(menu)
    time.sleep(0.2)
    option = input("Select an option to continue: ")
    while not option.isdigit() or int(option) > 5 or int(option) < 1:
        print("Error: Select a number from 1-5 to continue: ")
        time.sleep(0.2)
        option = input("Select an option to continue: ")
    option = int(option)

    if option == 1:
        while folders_lenght < 3:
            print("Creating new file...")
            time.sleep(1)
            title = input("Enter the title of the video: ")
            time.sleep(0.2)
            while title.strip() == "":
                print("You haven't entered anything.")
                title = input("Enter the title of the video: ")
            platform = input("Which platform is this going on?: ")
            time.sleep(0.2)
            while platform.strip() == "":
                print("You haven't entered anything.")
                platform = input("Which platform is this going on?: ")
            content_category = input("What category does it belong to: ")
            time.sleep(0.2)
            while content_category.strip() == "":
                print("You haven't entered anything.")
                content_category = input("Enter the content category: ")       
            content_status = input("What stage are you in creating this:\n'I' if it's still an Idea.\n'L' if it's still in Planning.\n'E' if it's being Edited.\n'R' if it's Ready to be posted.\n'P' if it's been Posted.\n: ")
            while content_status.upper() not in ["I","L","E","R","P"]:
                print("Error: Choose one of the given options and try again.")
                content_status = input("What stage are you in creating this:\n'I' if it's still an Idea.\n'L' if it's still in Planning.\n'E' if it's being Edited.\n'R' if it's Ready to be posted.\n'P' if it's been Posted.\n: ")
            if content_status.upper() == "I":
                content_status = "Idea"
            elif content_status.upper() == "L":
                content_status = "Planning"
            elif content_status.upper() == "E":
                content_status = "Editing"
            elif content_status.upper() == "R":
                content_status = "Ready"
            else:
                content_status = "Published"
            time.sleep(1)
            print("File created successfully!")
            session = True
            folder_info = {
            "Title": title.title(),
            "Platform": platform.title(),
            "Content category": content_category.title(),
            "Content status": content_status.title()
            }
            folders += [folder_info]
            folders_lenght += 1
            break
        else:
            print("Max number of folder reached. Press 4 to delete some and create space: ")
  
    elif option == 2:
        if session:
            folder_query = input("Select the file you would like to view (1,2,3):")
            while folder_query.isdigit() or int(folder_query) >= 1 or int(folder_query) <= 3:
                if int(folder_query) == 1:
                    folders += [folder_info]
                    print("""
-----------------------------------------------------
                  File 1 Details
-----------------------------------------------------

""")
                    print("Title:", folders[0]["Title"])
                    print("Platform:", folders[0]["Platform"])
                    print("Content Category:", folders[0]["Content category"])
                    print("Content Status:", folders[0]["Content status"])
                    print("""
-----------------------------------------------------
                  File 1 Details
-----------------------------------------------------
""")
                    break
                elif int(folder_query) == 2:
                    folders += [folder_info]
                    print("""
-----------------------------------------------------
                  File 2 Details
-----------------------------------------------------

""")
                    print("Title:", folders[1]["Title"])
                    print("Platform:", folders[1]["Platform"])
                    print("Content Category:", folders[1]["Content category"])
                    print("Content Status:", folders[1]["Content status"])
                    print("""
-----------------------------------------------------
                  File 2 Details
-----------------------------------------------------
""")
                    break
                elif int(folder_query) == 3:
                    folders += [folder_info]
                    print("""
-----------------------------------------------------
                  File 3 Details
-----------------------------------------------------

""")
                    print("Title:", folders[2]["Title"])
                    print("Platform:", folders[2]["Platform"])
                    print("Content Category:", folders[2]["Content category"])
                    print("Content Status:", folders[2]["Content status"])
                    print("""
-----------------------------------------------------
                 File 3 Details
-----------------------------------------------------
""")
                    break
            else:
                print("Invalid input: Try again.")
                folder_query = input("Select the file you would like to view (1,2,3):")
        else:
            print("No active file: Create a file to view (1).")
 
    elif option == 3:
        if session:
            query_1 = input("This will overwrite any selected file. Do you want to proceed? 'Y'/'N': ")
            while query_1.upper() not in ["Y","N"]:
                print("Invalid input: Select either 'Y' or 'N': ")
                query_1 = input("This will overwrite any selected file. Do you want to proceed? 'Y'/'N': ")
            if query_1.upper() == "Y":
                query_3 = input("Which file would you like to modify: (1,2,3)")
                while not query_3.isdigit() or int(query_3) < 1 or int(query_3) > 3:
                    print("Error: Select the file you would like to modify.")
                    query_3 = input("Which file would you like to modify: (1,2,3)")
                    
                if int(query_3) == 1:
                    print("Modifying file 1...")
                    title = input("Enter the title of the video: ")
                    time.sleep(0.2)
                    while title.strip() == "":
                        print("You haven't entered anything.")
                        title = input("Enter the title of the video: ")
                    platform = input("Which platform is this going on?: ")
                    time.sleep(0.2)
                    while platform.strip() == "":
                            print("You haven't entered anything.")
                            platform = input("Which platform is this going on?: ")
                    content_category = input("What category does it belong to: ")
                    time.sleep(0.2)
                    while content_category.strip() == "":
                        print("You haven't entered anything.")
                        content_category = input("Enter the content category: ")       
                    content_status = input("What stage are you in creating this:\n'I' if it's still an Idea.\n'L' if it's still in Planning.\n'E' if it's being Edited.\n'R' if it's Ready to be posted.\n'P' if it's been Posted.\n: ")
                    while content_status.upper() not in ["I","L","E","R","P"]:
                        print("Error: Choose one of the given options and try again.")
                        content_status = input("What stage are you in creating this:\n'I' if it's still an Idea.\n'L' if it's still in Planning.\n'E' if it's being Edited.\n'R' if it's Ready to be posted.\n'P' if it's been Posted.\n: ")
                    if content_status.upper() == "I":
                        content_status = "Idea"
                    elif content_status.upper() == "L":
                        content_status = "Planning"
                    elif content_status.upper() == "E":
                        content_status = "Editing"
                    elif content_status.upper() == "R":
                        content_status = "Ready"
                    else:
                        content_status = "Published"
                        time.sleep(1)
                    folders[0]["Title"] = title.title()
                    folders[0]["Platform"] = platform.title()
                    folders[0]["Content category"] = content_category.title()
                    folders[0]["Content status"] = content_status.title()
                    folders_lenght = folders_lenght
                    time.sleep(1)
                    print("File 1 modified successfully!")
                    
                if int(query_3) == 2:
                    print("Modifying file 2...")
                    title = input("Enter the title of the video: ")
                    time.sleep(0.2)
                    while title.strip() == "":
                        print("You haven't entered anything.")
                        title = input("Enter the title of the video: ")
                    platform = input("Which platform is this going on?: ")
                    time.sleep(0.2)
                    while platform.strip() == "":
                            print("You haven't entered anything.")
                            platform = input("Which platform is this going on?: ")
                    content_category = input("What category does it belong to: ")
                    time.sleep(0.2)
                    while content_category.strip() == "":
                        print("You haven't entered anything.")
                        content_category = input("Enter the content category: ")       
                    content_status = input("What stage are you in creating this:\n'I' if it's still an Idea.\n'L' if it's still in Planning.\n'E' if it's being Edited.\n'R' if it's Ready to be posted.\n'P' if it's been Posted.\n: ")
                    while content_status.upper() not in ["I","L","E","R","P"]:
                        print("Error: Choose one of the given options and try again.")
                        content_status = input("What stage are you in creating this:\n'I' if it's still an Idea.\n'L' if it's still in Planning.\n'E' if it's being Edited.\n'R' if it's Ready to be posted.\n'P' if it's been Posted.\n: ")
                    if content_status.upper() == "I":
                        content_status = "Idea"
                    elif content_status.upper() == "L":
                        content_status = "Planning"
                    elif content_status.upper() == "E":
                        content_status = "Editing"
                    elif content_status.upper() == "R":
                        content_status = "Ready"
                    else:
                        content_status = "Published"
                        time.sleep(1)

                    folders[1]["Title"] = title.title()
                    folders[1]["Platform"] = platform.title()
                    folders[1]["Content category"] = content_category.title()
                    folders[1]["Content status"] = content_status.title()
                    folders_lenght = folders_lenght
                    time.sleep(1)
                    print("File 2 modified successfully!")
                
                else:
                    print("Modifying file 3...")
                    title = input("Enter the title of the video: ")
                    time.sleep(0.2)
                    while title.strip() == "":
                        print("You haven't entered anything.")
                        title = input("Enter the title of the video: ")
                    platform = input("Which platform is this going on?: ")
                    time.sleep(0.2)
                    while platform.strip() == "":
                            print("You haven't entered anything.")
                            platform = input("Which platform is this going on?: ")
                    content_category = input("What category does it belong to: ")
                    time.sleep(0.2)
                    while content_category.strip() == "":
                        print("You haven't entered anything.")
                        content_category = input("Enter the content category: ")       
                    content_status = input("What stage are you in creating this:\n'I' if it's still an Idea.\n'L' if it's still in Planning.\n'E' if it's being Edited.\n'R' if it's Ready to be posted.\n'P' if it's been Posted.\n: ")
                    while content_status.upper() not in ["I","L","E","R","P"]:
                        print("Error: Choose one of the given options and try again.")
                        content_status = input("What stage are you in creating this:\n'I' if it's still an Idea.\n'L' if it's still in Planning.\n'E' if it's being Edited.\n'R' if it's Ready to be posted.\n'P' if it's been Posted.\n: ")
                    if content_status.upper() == "I":
                        content_status = "Idea"
                    elif content_status.upper() == "L":
                        content_status = "Planning"
                    elif content_status.upper() == "E":
                        content_status = "Editing"
                    elif content_status.upper() == "R":
                        content_status = "Ready"
                    else:
                        content_status = "Published"
                        time.sleep(1)
                    
                    session = True
                    folders[2]["Title"] = title.title()
                    folders[2]["Platform"] = platform.title()
                    folders[2]["Content category"] = content_category.title()
                    folders[2]["Content status"] = content_status.title()
                    folders_lenght = folders_lenght
                    time.sleep(1)
                    print("File modified successfully!")
        else:
            print("You need to create a file before modification.")
        
    elif option == 4:
        if session:
            print("This will delete a selected file.")
            query_2 = input("Choose folder to delete (1,2,3): ")
            while not query_2.isdigit() or int(query_2) < 1 or int(query_2) > 3:
                print("Invalid selection: (1,2,3)")
                query_2 = input("Choose folder to delete (1,2,3): ")
            else:
                if int(query_2) == 1:
                    folders += [folder_info]
                    print("File 1 deleted.")
                    folders[0]["Title"] = "Empty: Create a new file to fill."
                    folders[0]["Platform"] = "Empty: Create a new file to fill."
                    folders[0]["Content category"] = "Empty: Create a new file to fill."
                    folders[0]["Content status"] = "Empty: Create a new file to fill."
                    folders_lenght = folders_lenght - 1
                    
                elif int(query_2) == 2:
                    folders += [folder_info]
                    print("File 2 deleted.")
                    folders[1]["Title"] = "Empty: Create a new file to fill."
                    folders[1]["Platform"] = "Empty: Create a new file to fill."
                    folders[1]["Content category"] = "Empty: Create a new file to fill."
                    folders[1]["Content status"] = "Empty: Create a new file to fill."
                    folders_lenght = folders_lenght - 1
                    
                else:
                    folders += [folder_info]
                    print("File 3 deleted.")
                    folders[2]["Title"] = "Empty: Create a new file to fill."
                    folders[2]["Platform"] = "Empty: Create a new file to fill."
                    folders[2]["Content category"] = "Empty: Create a new file to fill."
                    folders[2]["Content status"] = "Empty: Create a new file to fill."
                    folders_lenght = folders_lenght - 1
        else:
            print("No file was created.")

    else:
        print("Goodbye: See you again. ")
        print("Closing application...")
        for x in range(3,0,-1):
            time.sleep(1)
            print(x)
        print("Closed.")    
        break