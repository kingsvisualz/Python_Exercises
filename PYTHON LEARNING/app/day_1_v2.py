import time

bar = "-" * 53
print(f"""{bar}
        Kings Visualz — Creator Command Centre
{bar}
      Turn ideas into reality. Let's get to work!""")
menu = """
Main Menu
1. Create a new file.
2. View all files.
3. Modify file details.
4. Delete files.
5. Exit application.
"""

session = False
file_1_info = {}
file_2_info = {}
file_3_info = {}
folder = []
used_folders = 0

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
        if used_folders < 3:
            print("Creating new file...")
            time.sleep(1)
            
            title = input("Enter the title of the video: ")
            time.sleep(0.2)
            while title.strip() == "":
                print("You haven't entered anything.")
                title = input("Enter the title of the video: ")
            
            platform = input(f"Which platform is this going on?:\nEnter 'Y' if it's Youtube.\nEnter 'T' if it's Tiktok.\nEnter 'I' if it's Instagram.\nEnter 'F' if it's Facebook.\nEnter 'X' if it's X.\nEnter 'O' if its not listed above.\n\nSelect an opton to proceed:  ")
            
            while platform.upper() not in ["Y","T","I","F","X","O"] or len(platform) > 1:
                print("Error: Choose one of the given options and try again.")
                platform = input(f"Which platform is this going on?:\nEnter 'Y' if it's Youtube.\nEnter 'T' if it's Tiktok.\nEnter 'I' if it's Instagram.\nEnter 'F' if it's Facebook.\nEnter 'X' if it's X.\nEnter 'O' if its not listed above.\n\nSelect an opton to proceed:  ")
            if platform.upper() == "Y":
                platform = "Youtube"
            elif platform.upper() == "T":
                platform = "Tiktok"
            elif platform.upper() == "I":
                platform = "Instagram"
            elif platform.upper() == "F":
                platform = "Facebook"
            elif platform.upper() == "X":
                platform = "X"
            else:
                platform = "Other"
            
            content_category = input("What content category does it belong to: ")
            time.sleep(0.2)
            while content_category.strip() == "":
                print("You haven't entered anything.")
                content_category = input("Enter the content category: ")       
            
            content_status = input(f"What stage are you in creating this:\nEnter 'I' if it's still an Idea.\nEnter 'L' if it's still in Planning.\nEnter 'E' if it's being Edited.\nEnter 'R' if it's Ready to be posted.\nEnter 'P' if it's been Posted.\n\nSelect an opton to proceed:  ")
            
            while content_status.upper() not in ["I","L","E","R","P"] or len(content_status) > 1:
                print("Error: Choose one of the given options and try again.")
                content_status = input(f"What stage are you in creating this:\nEnter 'I' if it's still an Idea.\nEnter 'L' if it's still in Planning.\nEnter 'E' if it's being Edited.\nEnter 'R' if it's Ready to be posted.\nEnter 'P' if it's been Posted.\n\nSelect an opton to proceed:  ")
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
            
            file_info = {
            "Title": title.title(),
            "Platform": platform.title(),
            "Content category": content_category.title(),
            "Content status": content_status.title()
            }
            
            time.sleep(1)
            print("File created successfully!")
            session = True

            if used_folders == 0:
                slot_query = input("Which slot would you like to store this in: (1,2,3)")
                while not slot_query.isdigit() or int(slot_query) < 1 or int(slot_query) > 3:
                    print("Error: Select a number from 1-3 to continue: ")
                    slot_query = input("Which slot would you like to store this in: (1,2,3)")
                
                if int(slot_query) == 1:
                    file_1_info = file_info
                    used_folders += 1
                    print("Slot 1 is filled.")
                    folder = [file_1_info,{"2":"Empty"},{"3":"Empty"}]
                    
                elif int(slot_query) == 2:
                    file_2_info = file_info
                    used_folders += 1
                    print("Slot 2 is filled.")
                    folder = [{"1":"Empty"},file_2_info,{"3":"Empty"}]
                    
                else:
                    file_3_info = file_info
                    used_folders += 1
                    print("Slot 3 is filled.")
                    folder = [{"1":"Empty"},{"2":"Empty"},file_3_info]
        
            elif used_folders == 1:
                
                if folder[2] == file_3_info:
                    slot_query = input("Which slot would you like to store this in: (1,2)")
                    while not slot_query.isdigit() or int(slot_query) < 1 or int(slot_query) > 2:
                        print("Error: Select a number from 1-2 to continue: ")
                        slot_query = input("Which slot would you like to store this in: (1,2)")
                    
                    if int(slot_query) == 1:
                        file_1_info = file_info
                        used_folders += 1
                        print("Slot 1 filled.")
                        folder = [file_1_info,{"2":"Empty"},file_3_info]
                            
                    else:
                        file_2_info = file_info
                        used_folders += 1
                        print("Slot 2 filled.")
                        folder = [{"1":"Empty"},file_2_info,file_3_info]
                      
                elif folder[1] == file_2_info:
                    slot_query = input("Which slot would you like to store this in: (1,3)")
                    while not slot_query.isdigit() or int(slot_query) < 1 or int(slot_query) > 3 or int(slot_query) == 2:
                        print("Error: Select a number from (1,3) to continue: ")
                        slot_query = input("Which slot would you like to store this in: (1,3)")
                        
                    if int(slot_query) == 1:
                        file_1_info = file_info
                        used_folders += 1
                        print("Slot 1 filled.")
                        folder = [file_1_info,file_2_info,{"3":"Empty"}]
                    else:
                        file_3_info = file_info
                        used_folders += 1
                        print("Slot 3 filled.")
                        folder = [{"1":"Empty"},file_2_info,file_3_info]
                        
                elif folder[0] == file_1_info:
                    slot_query = input("Which slot would you like to store this in: (2,3)")
                    while not slot_query.isdigit() or int(slot_query) < 2 or int(slot_query) > 3:
                        print("Error: Select a number from (2,3) to continue: ")
                        slot_query = input("Which slot would you like to store this in: (2,3)")
                        
                    if int(slot_query) == 2:
                        file_2_info = file_info
                        used_folders += 1
                        print("Slot 2 filled.")
                        folder = [file_1_info,file_2_info,{"3":"Empty"}]
                    else:
                        file_3_info = file_info
                        used_folders += 1
                        print("Slot 3 filled.")
                        folder = [file_1_info,{"2":"Empty"},file_3_info]

            elif used_folders == 2:
                
                if folder[2] == {"3":"Empty"}:
                    file_3_info = file_info
                    used_folders += 1
                    print("Slot 3 filled.")
                    folder = [file_1_info,file_2_info,file_3_info]
                        
                elif folder[1] == {"2":"Empty"}:
                    file_2_info = file_info
                    used_folders += 1
                    print("Slot 2 filled")
                    folder = [file_1_info,file_2_info,file_3_info]
                    
                elif folder[0] == {"1":"Empty"}:
                    file_1_info = file_info
                    used_folders += 1
                    print("Slot 1 filled.")
                    folder = [file_1_info,file_2_info,file_3_info]
        
        else:
            print("Max number of files reached.\nSelect '4' in the menu to delete some and create space.")
    
    elif option == 2:
        if session:
            folder_query = input("Select the file you would like to view (1,2,3):")
            while folder_query.isdigit() and (int(folder_query) >= 1 or int(folder_query) <= 3):
                if int(folder_query) == 1:
                    if folder[0] == {"1":"Empty"}:
                        print("This slot is empty.")
                    else:
                        folder[0] = file_1_info
                        print(f"""
{bar}
                File 1 Details
{bar}""")
                        time.sleep(0.2)
                        print("Title:", folder[0]["Title"])
                        time.sleep(0.2)
                        print("Platform:", folder[0]["Platform"])
                        time.sleep(0.2)
                        print("Content Category:", folder[0]["Content category"])
                        time.sleep(0.2)
                        print("Content Status:", folder[0]["Content status"])
                        print(f"""{bar}
                File 1 Details
{bar}""")
                    break
                
                elif int(folder_query) == 2:
                    if folder[1] == {"2":"Empty"}:
                        print("This slot is empty.")
                    else:
                        folder[1] = file_2_info
                        print(f"""
{bar}
                File 2 Details
{bar}""")
                        time.sleep(0.2)
                        print("Title:", folder[1]["Title"])
                        time.sleep(0.2)
                        print("Platform:", folder[1]["Platform"])
                        time.sleep(0.2)
                        print("Content Category:", folder[1]["Content category"])
                        time.sleep(0.2)
                        print("Content Status:", folder[1]["Content status"])
                        print(f"""{bar}
                File 2 Details
{bar}""")
                        break
                    break
                
                elif int(folder_query) == 3:
                    if folder[2] == {"3":"Empty"}:
                        print("This slot is empty.")
                    else:
                        folder[2] = file_3_info
                        print(f"""
{bar}
                File 3 Details
{bar}""")
                        time.sleep(0.2)
                        print("Title:", folder[2]["Title"])
                        time.sleep(0.2)
                        print("Platform:", folder[2]["Platform"])
                        time.sleep(0.2)
                        print("Content Category:", folder[2]["Content category"])
                        time.sleep(0.2)
                        print("Content Status:", folder[2]["Content status"])
                        print(f"""{bar}
                File 3 Details
{bar}""")
                    break
            else:
                print("Invalid selection: Try again.")
                folder_query = input("Select the file you would like to view (1,2,3):")
        
        else:
            print("No files have been created: Select '1' from the menu to create a file.")
       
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
                    if folder[0] == {"1":"Empty"}:
                        print("Error: This slot is empty.")
                    else:
                        print("Modifying file 1...")
                        title = input("Enter the title of the video: ")
                        time.sleep(0.2)
                        while title.strip() == "":
                            print("You haven't entered anything.")
                            title = input("Enter the title of the video: ")
                        
                        platform = input(f"Which platform is this going on?:\nEnter 'Y' if it's Youtube.\nEnter 'T' if it's Tiktok.\nEnter 'I' if it's Instagram.\nEnter 'F' if it's Facebook.\nEnter 'X' if it's X.\nEnter 'O' if its not listed above.\n\nSelect an opton to proceed:  ")
                        
                        while platform.upper() not in ["Y","T","I","F","X","O"] or len(platform) > 1:
                            print("Error: Choose one of the given options and try again.")
                            platform = input(f"Which platform is this going on?:\nEnter 'Y' if it's Youtube.\nEnter 'T' if it's Tiktok.\nEnter 'I' if it's Instagram.\nEnter 'F' if it's Facebook.\nEnter 'X' if it's X.\nEnter 'O' if its not listed above.\n\nSelect an opton to proceed:  ")
                        if platform.upper() == "Y":
                            platform = "Youtube"
                        elif platform.upper() == "T":
                            platform = "Tiktok"
                        elif platform.upper() == "I":
                            platform = "Instagram"
                        elif platform.upper() == "F":
                            platform = "Facebook"
                        elif platform.upper() == "X":
                            platform = "X"
                        else:
                            platform = "Other"
                        
                        content_category = input("What content category does it belong to: ")
                        time.sleep(0.2)
                        while content_category.strip() == "":
                            print("You haven't entered anything.")
                            content_category = input("Enter the content category: ")       
                        
                        content_status = input(f"What stage are you in creating this:\nEnter 'I' if it's still an Idea.\nEnter 'L' if it's still in Planning.\nEnter 'E' if it's being Edited.\nEnter 'R' if it's Ready to be posted.\nEnter 'P' if it's been Posted.\n\nSelect an opton to proceed:  ")
                        
                        while content_status.upper() not in ["I","L","E","R","P"] or len(content_status) > 1:
                            print("Error: Choose one of the given options and try again.")
                            content_status = input(f"What stage are you in creating this:\nEnter 'I' if it's still an Idea.\nEnter 'L' if it's still in Planning.\nEnter 'E' if it's being Edited.\nEnter 'R' if it's Ready to be posted.\nEnter 'P' if it's been Posted.\n\nSelect an opton to proceed:  ")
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
                        
                        file_info = {
                        "Title": title.title(),
                        "Platform": platform.title(),
                        "Content category": content_category.title(),
                        "Content status": content_status.title()
                        }
                        session = True
                        time.sleep(1)
                        file_1_info = file_info
                        folder[0] = file_1_info
                        print("File 1 modified successfully!")
                    
                elif int(query_3) == 2:
                    if folder[1] == {"2":"Empty"}:
                        print("Error: This slot is empty.")
                    else:
                        print("Modifying file 2...")
                        title = input("Enter the title of the video: ")
                        time.sleep(0.2)
                        while title.strip() == "":
                            print("You haven't entered anything.")
                            title = input("Enter the title of the video: ")
                        
                        platform = input(f"Which platform is this going on?:\nEnter 'Y' if it's Youtube.\nEnter 'T' if it's Tiktok.\nEnter 'I' if it's Instagram.\nEnter 'F' if it's Facebook.\nEnter 'X' if it's X.\nEnter 'O' if its not listed above.\n\nSelect an opton to proceed:  ")
                        
                        while platform.upper() not in ["Y","T","I","F","X","O"] or len(platform) > 1:
                            print("Error: Choose one of the given options and try again.")
                            platform = input(f"Which platform is this going on?:\nEnter 'Y' if it's Youtube.\nEnter 'T' if it's Tiktok.\nEnter 'I' if it's Instagram.\nEnter 'F' if it's Facebook.\nEnter 'X' if it's X.\nEnter 'O' if its not listed above.\n\nSelect an opton to proceed:  ")
                        if platform.upper() == "Y":
                            platform = "Youtube"
                        elif platform.upper() == "T":
                            platform = "Tiktok"
                        elif platform.upper() == "I":
                            platform = "Instagram"
                        elif platform.upper() == "F":
                            platform = "Facebook"
                        elif platform.upper() == "X":
                            platform = "X"
                        else:
                            platform = "Other"
                        
                        content_category = input("What content category does it belong to: ")
                        time.sleep(0.2)
                        while content_category.strip() == "":
                            print("You haven't entered anything.")
                            content_category = input("Enter the content category: ")       
                        
                        content_status = input(f"What stage are you in creating this:\nEnter 'I' if it's still an Idea.\nEnter 'L' if it's still in Planning.\nEnter 'E' if it's being Edited.\nEnter 'R' if it's Ready to be posted.\nEnter 'P' if it's been Posted.\n\nSelect an opton to proceed:  ")
                        
                        while content_status.upper() not in ["I","L","E","R","P"] or len(content_status) > 1:
                            print("Error: Choose one of the given options and try again.")
                            content_status = input(f"What stage are you in creating this:\nEnter 'I' if it's still an Idea.\nEnter 'L' if it's still in Planning.\nEnter 'E' if it's being Edited.\nEnter 'R' if it's Ready to be posted.\nEnter 'P' if it's been Posted.\n\nSelect an opton to proceed:  ")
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
                        
                        file_info = {
                        "Title": title.title(),
                        "Platform": platform.title(),
                        "Content category": content_category.title(),
                        "Content status": content_status.title()
                        }
                        session = True
                        time.sleep(1)
                        file_2_info = file_info
                        folder[1] = file_2_info
                        print("File 2 modified successfully!")
                
                else:
                    if folder[2] == {"3":"Empty"}:
                        print("Error: This slot is empty.")
                    else:
                        print("Modifying file 3...")
                        title = input("Enter the title of the video: ")
                        time.sleep(0.2)
                        while title.strip() == "":
                            print("You haven't entered anything.")
                            title = input("Enter the title of the video: ")
                        
                        platform = input(f"Which platform is this going on?:\nEnter 'Y' if it's Youtube.\nEnter 'T' if it's Tiktok.\nEnter 'I' if it's Instagram.\nEnter 'F' if it's Facebook.\nEnter 'X' if it's X.\nEnter 'O' if its not listed above.\n\nSelect an opton to proceed:  ")
                        
                        while platform.upper() not in ["Y","T","I","F","X","O"] or len(platform) > 1:
                            print("Error: Choose one of the given options and try again.")
                            platform = input(f"Which platform is this going on?:\nEnter 'Y' if it's Youtube.\nEnter 'T' if it's Tiktok.\nEnter 'I' if it's Instagram.\nEnter 'F' if it's Facebook.\nEnter 'X' if it's X.\nEnter 'O' if its not listed above.\n\nSelect an opton to proceed:  ")
                        if platform.upper() == "Y":
                            platform = "Youtube"
                        elif platform.upper() == "T":
                            platform = "Tiktok"
                        elif platform.upper() == "I":
                            platform = "Instagram"
                        elif platform.upper() == "F":
                            platform = "Facebook"
                        elif platform.upper() == "X":
                            platform = "X"
                        else:
                            platform = "Other"
                        
                        content_category = input("What content category does it belong to: ")
                        time.sleep(0.2)
                        while content_category.strip() == "":
                            print("You haven't entered anything.")
                            content_category = input("Enter the content category: ")       
                        
                        content_status = input(f"What stage are you in creating this:\nEnter 'I' if it's still an Idea.\nEnter 'L' if it's still in Planning.\nEnter 'E' if it's being Edited.\nEnter 'R' if it's Ready to be posted.\nEnter 'P' if it's been Posted.\n\nSelect an opton to proceed:  ")
                        
                        while content_status.upper() not in ["I","L","E","R","P"] or len(content_status) > 1:
                            print("Error: Choose one of the given options and try again.")
                            content_status = input(f"What stage are you in creating this:\nEnter 'I' if it's still an Idea.\nEnter 'L' if it's still in Planning.\nEnter 'E' if it's being Edited.\nEnter 'R' if it's Ready to be posted.\nEnter 'P' if it's been Posted.\n\nSelect an opton to proceed:  ")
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
                        
                        file_info = {
                        "Title": title.title(),
                        "Platform": platform.title(),
                        "Content category": content_category.title(),
                        "Content status": content_status.title()
                        }
                        session = True
                        time.sleep(1)
                        file_3_info = file_info
                        folder[2] = file_3_info
                        print("File 3 modified successfully!")

        else:
            print("You need to create a file before modification.")
    
    elif option == 4:
        if session:
            print("This will delete a selected file.")
            time.sleep(0.2)
            query_2 = input("Choose folder to delete (1,2,3): ")
            while not query_2.isdigit() or int(query_2) < 1 or int(query_2) > 3:
                print("Invalid selection: (1,2,3)")
                time.sleep(0.2)
                query_2 = input("Choose folder to delete (1,2,3): ")
            
            while 0 > used_folders > 4:
                if int(query_2) == 1:
                    if folder[0] == {"1":"Empty"}:
                        print("The slot is already empty.")
                        break
                    
                    else:
                        folder[0] = file_1_info
                        print("File 1 deleted.")
                        used_folders -= 1
                        folder[0] = {"1":"Empty"}
                        break
                        
                elif int(query_2) == 2:
                    if folder[1] == {"2":"Empty"}:
                        print("The slot is already empty.")
                        break
                    
                    else:
                        folder[1] = file_2_info
                        print("File 2 deleted.")
                        used_folders -= 1
                        folder[1] = {"2":"Empty"}
                        break
                        
                else:
                    if folder[2] == {"3":"Empty"}:
                        print("The slot is already empty.")
                        break
                    
                    else:
                        folder[2] = file_2_info
                        print("File 3 deleted.")
                        used_folders -= 1
                        folder[2] = {"3":"Empty"}
                        break
            
            else:
                print("You have not created a file.")
                break
        
        else:
            print("No file was created: Select '1' from the menu to create a file.")
        
        if used_folders == 0:
            session = False
    
    else:
        print("Goodbye: See you again. ")
        print("Closing application...")
        for x in range(3,-1,-1):
            time.sleep(1)
            print(".")
        break