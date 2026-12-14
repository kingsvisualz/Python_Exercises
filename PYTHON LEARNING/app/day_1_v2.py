import time

bar = "-" * 57
bar_2 = "=" * 57
print(f"""
┌───────────────────────────────────────────────────────┐
│         Kings Visualz — Creator Command Centre        │
├───────────────────────────────────────────────────────┤
├───────────────────────────────────────────────────────┤
│       Turn ideas into reality. Let's get to work!     │
└───────────────────────────────────────────────────────┘
""")

menu = """
┌───────────────────────────────────────────────────────┐
│                       Main Menu                       │
└───────────────────────────────────────────────────────┘
┌──────────────────────────┐  ┌─────────────────────────┐
│ [1] Create a New File    │  │    [2] View Files       │
└──────────────────────────┘  └─────────────────────────┘
┌──────────────────────────┐  ┌─────────────────────────┐
│ [3] Modify File Details  │  │    [4] Delete Files     │
└──────────────────────────┘  └─────────────────────────┘
┌───────────────────────────────────────────────────────┐
│                  [5] Exit Application                 │
└───────────────────────────────────────────────────────┘
"""

session = False
file_1_info = {}
file_2_info = {}
file_3_info = {}
folder = []
used_folders = 0

while True:
    time.sleep(1)
    print()
    
    print(bar_2)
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
            
            title = input("\nEnter the title of the video: ")
            time.sleep(0.2)
            while title.strip() == "" or len(title) > 30:
                print("The title must be between 1 - 30 characters.")
                title = input("Enter the title of the video: ")
            
            print()
            platform = input("""Which platform is this going on?
[Y] YouTube   [T] TikTok   [I] Instagram
[F] Facebook  [X] X        [O] Other
Select platform: """)

            
            while platform.upper() not in ["Y","T","I","F","X","O"] or len(platform) > 1:
                print("Error: Choose one of the given options and try again.")
                platform = input("""Which platform is this going on?
[Y] YouTube   [T] TikTok   [I] Instagram
[F] Facebook  [X] X        [O] Other
Select platform: """)
                
            if platform.upper() == "Y":
                platform = "Youtube."
            elif platform.upper() == "T":
                platform = "Tiktok."
            elif platform.upper() == "I":
                platform = "Instagram."
            elif platform.upper() == "F":
                platform = "Facebook."
            elif platform.upper() == "X":
                platform = "X."
            else:
                platform = "Other."
            
            print()
            content_category = input("What content category does it belong to: ")
            time.sleep(0.2)
            while content_category.strip() == "" or len(content_category) > 30:
                print("Content category must be between 1 - 30 characters.")
                content_category = input("Enter the content category: ")       
            
            print()
            content_status = input("""What stage are you in creating this?
[I] Idea      [L] Planning   [E] Editing
[R] Ready     [P] Posted
Select stage: """)

            
            while content_status.upper() not in ["I","L","E","R","P"] or len(content_status) > 1:
                print("Error: Choose one of the given options and try again.")
                content_status = input("""What stage are you in creating this?
[I] Idea      [L] Planning   [E] Editing
[R] Ready     [P] Posted
Select stage: """)

            if content_status.upper() == "I":
                content_status = "Idea."
            elif content_status.upper() == "L":
                content_status = "Planning."
            elif content_status.upper() == "E":
                content_status = "Editing."
            elif content_status.upper() == "R":
                content_status = "Ready."
            else:
                content_status = "Published."
            
            if not title.endswith((".","!","?")):
                title += "."
            else:
                title = title
            if not content_category.endswith((".","!","?")):
                content_category += "."
            else:
                content_category = content_category
                
            file_info = {
            "Title": title.title(),
            "Platform": platform.title(),
            "Content category": content_category.title(),
            "Content status": content_status.title()
            }
            print()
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
            folder_query = input("Select the file you would like to view (1,2,3) Select 'A' to view all: ")
            
            while not folder_query.upper() in ["1","2","3","A"] or len(folder_query) > 1:
                print("Invalid selection: Try again.")
                folder_query = input("Select the file you would like to view (1,2,3) Select 'A' to view all:")
                
            else:
                if folder_query.upper() == "A" and len(folder_query) == 1:
                    if folder == [file_1_info,file_2_info,file_3_info]:
                        folder[0] = file_1_info
                        print(bar)
                        print("""
┌───────────────────────────────────────────────────────┐
│                    File 1 Details                     │
└───────────────────────────────────────────────────────┘""")
                        time.sleep(0.2)
                        print(f"│  Title            : {folder[0]['Title']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Platform         : {folder[0]['Platform']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Content Category : {folder[0]['Content category']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Content Status   : {folder[0]['Content status']:<34}│")
                        print("""┌───────────────────────────────────────────────────────┐
│                    File 1 Details                     │
└───────────────────────────────────────────────────────┘
""")
                        print(bar)
                        folder[1] = file_2_info
                        print("""
┌───────────────────────────────────────────────────────┐
│                    File 2 Details                     │
└───────────────────────────────────────────────────────┘""")
                        time.sleep(0.2)
                        print(f"│  Title            : {folder[1]['Title']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Platform         : {folder[1]['Platform']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Content Category : {folder[1]['Content category']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Content Status   : {folder[1]['Content status']:<34}│")
                        print("""┌───────────────────────────────────────────────────────┐
│                    File 2 Details                     │
└───────────────────────────────────────────────────────┘
""")
                        folder[2] = file_3_info
                        print(bar)
                        print("""
┌───────────────────────────────────────────────────────┐
│                    File 3 Details                     │
└───────────────────────────────────────────────────────┘""")
                        time.sleep(0.2)
                        print(f"│  Title            : {folder[2]['Title']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Platform         : {folder[2]['Platform']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Content Category : {folder[2]['Content category']:<34}│")
                        time.sleep(0.2)
                        print(f"│  Content Status   : {folder[2]['Content status']:<34}│")
                        print("""┌───────────────────────────────────────────────────────┐
│                    File 3 Details                     │
└───────────────────────────────────────────────────────┘""")
                    
                    else:
                        print("All slots must be filled to view at once.")
                
                elif (folder_query.isdigit() and (int(folder_query) >= 1 or int(folder_query) <= 3)) and len(folder_query) == 1:
                    if int(folder_query) == 1:
                        if folder[0] == {"1":"Empty"}:
                            print("This slot is empty.")
                        else:
                            folder[0] = file_1_info
                            print("""
┌───────────────────────────────────────────────────────┐
│                    File 1 Details                     │
└───────────────────────────────────────────────────────┘""")
                            time.sleep(0.2)
                            print(f"│  Title            : {folder[0]['Title']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Platform         : {folder[0]['Platform']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Content Category : {folder[0]['Content category']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Content Status   : {folder[0]['Content status']:<34}│")
                            print("""┌───────────────────────────────────────────────────────┐
│                    File 1 Details                     │
└───────────────────────────────────────────────────────┘
""")

                    elif int(folder_query) == 2:
                        if folder[1] == {"2":"Empty"}:
                            print("This slot is empty.")
                        else:
                            folder[1] = file_2_info
                            print("""
┌───────────────────────────────────────────────────────┐
│                    File 2 Details                     │
└───────────────────────────────────────────────────────┘""")
                            time.sleep(0.2)
                            print(f"│  Title            : {folder[1]['Title']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Platform         : {folder[1]['Platform']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Content Category : {folder[1]['Content category']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Content Status   : {folder[1]['Content status']:<34}│")
                            print("""┌───────────────────────────────────────────────────────┐
│                    File 2 Details                     │
└───────────────────────────────────────────────────────┘
""")
                
                    elif int(folder_query) == 3:
                        if folder[2] == {"3":"Empty"}:
                            print("This slot is empty.")
                        else:
                            folder[2] = file_3_info
                            print("""
┌───────────────────────────────────────────────────────┐
│                    File 3 Details                     │
└───────────────────────────────────────────────────────┘""")
                            time.sleep(0.2)
                            print(f"│  Title            : {folder[2]['Title']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Platform         : {folder[2]['Platform']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Content Category : {folder[2]['Content category']:<34}│")
                            time.sleep(0.2)
                            print(f"│  Content Status   : {folder[2]['Content status']:<34}│")
                            print("""┌───────────────────────────────────────────────────────┐
│                    File 3 Details                     │
└───────────────────────────────────────────────────────┘
""")
    
        else:
            print("No files have been created: Select '1' from the menu to create a file.")
       
    elif option == 3:
        if session:
            query_1 = input("This will modify any selected file. Do you want to proceed? 'Y'/'N': ")
            while query_1.upper() not in ["Y","N"] or len(query_1) > 1:
                print("Invalid input: Select either 'Y' or 'N': ")
                query_1 = input("This will modify any selected file. Do you want to proceed? 'Y'/'N': ")
            if query_1.upper() == "Y":
                query_3 = input("Which file would you like to modify: (1,2,3)")
                while not query_3.isdigit() or int(query_3) < 1 or int(query_3) > 3:
                    print("Error: Select the file you would like to modify.")
                    query_3 = input("Which file would you like to modify: (1,2,3)")
                print("If you don't wish to modify a particular field, just skip it by hitting Enter.")    
                if int(query_3) == 1:
                    if folder[0] == {"1":"Empty"}:
                        print("Error: This slot is empty.")
                    else:
                        print("Modifying file 1...")
                        print()
                        title = input("Enter the title of the video: ")
                        time.sleep(0.2)
                        
                        while len(title) > 30:
                            print("The title must be between 1 - 30 characters.")
                            title = input("Enter the title of the video: ")
                        
                        print()
                        platform = input("""Which platform is this going on?
[Y] YouTube   [T] TikTok   [I] Instagram
[F] Facebook  [X] X        [O] Other
Select platform: """)

                        while platform.upper() not in ["Y","T","I","F","X","O",""] or len(platform) > 1:
                            print("Error: Choose one of the given options and try again.")
                            platform = input("""Which platform is this going on?
[Y] YouTube   [T] TikTok   [I] Instagram
[F] Facebook  [X] X        [O] Other
Select platform: """)

                        if platform.upper() == "Y":
                            platform = "Youtube."
                        elif platform.upper() == "T":
                            platform = "Tiktok."
                        elif platform.upper() == "I":
                            platform = "Instagram."
                        elif platform.upper() == "F":
                            platform = "Facebook."
                        elif platform.upper() == "X":
                            platform = "X."
                        elif platform.strip() == "":
                            platform = folder[0]["Platform"]
                        else:
                            platform = "Other."
                        
                        print()
                        content_category = input("What content category does it belong to: ")
                        time.sleep(0.2)      
                        
                        while len(content_category) > 30:
                            print("Content category must be between 1 - 30 characters.")
                            content_category = input("What content category does it belong to: ")
                        
                        print()
                        content_status = input("""What stage are you in creating this?
[I] Idea      [L] Planning   [E] Editing
[R] Ready     [P] Posted
Select stage: """)

                        
                        while content_status.upper() not in ["I","L","E","R","P",""] or len(content_status) > 1:
                            print("Error: Choose one of the given options and try again.")
                            content_status = input("""What stage are you in creating this?
[I] Idea      [L] Planning   [E] Editing
[R] Ready     [P] Posted
Select stage: """)

                        if content_status.upper() == "I":
                            content_status = "Idea."
                        elif content_status.upper() == "L":
                            content_status = "Planning."
                        elif content_status.upper() == "E":
                            content_status = "Editing."
                        elif content_status.upper() == "R":
                            content_status = "Ready."
                        elif content_status.strip() == "":
                            content_status = folder[0]["Content status"]
                        else:
                            content_status = "Published."
                        if title.strip() == "":
                            title = folder[0]["Title"]
                        if content_category.strip() == "":
                            content_category = folder[0]["Content category"]
                        
                        if title.strip() != "" and not title.endswith((".","!","?")):
                            title += "."
                        else:
                            title = title
                        if content_category.strip() != "" and not content_category.endswith((".","!","?")):
                            content_category += "."
                        else:
                            content_category = content_category
 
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
                        print()
                        print("File 1 modified successfully!")
                    
                elif int(query_3) == 2:
                    if folder[1] == {"2":"Empty"}:
                        print("Error: This slot is empty.")
                    else:
                        print("Modifying file 2...")
                        print()
                        title = input("Enter the title of the video: ")
                        time.sleep(0.2)
                        
                        while len(title) > 30:
                            print("The title must be between 1 - 30 characters.")
                            title = input("Enter the title of the video: ")
                        
                        print()
                        platform = input("""Which platform is this going on?
[Y] YouTube   [T] TikTok   [I] Instagram
[F] Facebook  [X] X        [O] Other
Select platform: """)

                        while platform.upper() not in ["Y","T","I","F","X","O",""] or len(platform) > 1:
                            print("Error: Choose one of the given options and try again.")
                            platform = input("""Which platform is this going on?
[Y] YouTube   [T] TikTok   [I] Instagram
[F] Facebook  [X] X        [O] Other
Select platform: """)

                        if platform.upper() == "Y":
                            platform = "Youtube."
                        elif platform.upper() == "T":
                            platform = "Tiktok."
                        elif platform.upper() == "I":
                            platform = "Instagram."
                        elif platform.upper() == "F":
                            platform = "Facebook."
                        elif platform.upper() == "X":
                            platform = "X."
                        elif platform.strip() == "":
                            platform = folder[1]["Platform"]
                        else:
                            platform = "Other."
                        
                        print()
                        content_category = input("What content category does it belong to: ")
                        time.sleep(0.2)   
                        
                        while len(content_category) > 30:
                            print("Content category must be between 1 - 30 characters.")
                            content_category = input("What content category does it belong to: ")
                        
                        print()
                        content_status = input("""What stage are you in creating this?
[I] Idea      [L] Planning   [E] Editing
[R] Ready     [P] Posted
Select stage: """)

                        
                        while content_status.upper() not in ["I","L","E","R","P",""] or len(content_status) > 1:
                            print("Error: Choose one of the given options and try again.")
                            content_status = input("""What stage are you in creating this?
[I] Idea      [L] Planning   [E] Editing
[R] Ready     [P] Posted
Select stage: """)

                        if content_status.upper() == "I":
                            content_status = "Idea."
                        elif content_status.upper() == "L":
                            content_status = "Planning."
                        elif content_status.upper() == "E":
                            content_status = "Editing."
                        elif content_status.upper() == "R":
                            content_status = "Ready."
                        elif content_status.strip() == "":
                            content_status = folder[1]["Content status"]
                        else:
                            content_status = "Published."
                        
                        if title.strip() == "":
                            title = folder[1]["Title"]
                        if content_category.strip() == "":
                            content_category = folder[1]["Content category"]
                        
                        if title.strip() != "" and not title.endswith((".","!","?")):
                            title += "."
                        else:
                            title = title
                        if content_category.strip() != "" and not content_category.endswith((".","!","?")):
                            content_category += "."
                        else:
                            content_category = content_category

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
                        print()
                        title = input("Enter the title of the video: ")
                        time.sleep(0.2)
                        
                        while len(title) > 30:
                            print("The title must be between 1 - 30 characters.")
                            title = input("Enter the title of the video: ")
                        
                        print()
                        platform = input("""Which platform is this going on?
[Y] YouTube   [T] TikTok   [I] Instagram
[F] Facebook  [X] X        [O] Other
Select platform: """)

                        
                        while platform.upper() not in ["Y","T","I","F","X","O",""] or len(platform) > 1:
                            print("Error: Choose one of the given options and try again.")
                            platform = input("""Which platform is this going on?
[Y] YouTube   [T] TikTok   [I] Instagram
[F] Facebook  [X] X        [O] Other
Select platform: """)

                        if platform.upper() == "Y":
                            platform = "Youtube."
                        elif platform.upper() == "T":
                            platform = "Tiktok."
                        elif platform.upper() == "I":
                            platform = "Instagram."
                        elif platform.upper() == "F":
                            platform = "Facebook."
                        elif platform.upper() == "X":
                            platform = "X."
                        elif platform.strip() == "":
                            platform = folder[2]["Platform"]
                        else:
                            platform = "Other."
                        
                        print()
                        content_category = input("What content category does it belong to: ")
                        time.sleep(0.2)      
                        
                        while len(content_category) > 30:
                            print("Content category must be between 1 - 30 characters.")
                            content_category = input("What content category does it belong to: ")
                        
                        print()
                        content_status = input("""What stage are you in creating this?
[I] Idea      [L] Planning   [E] Editing
[R] Ready     [P] Posted
Select stage: """)

                        
                        while content_status.upper() not in ["I","L","E","R","P",""] or len(content_status) > 1:
                            print("Error: Choose one of the given options and try again.")
                            content_status = input("""What stage are you in creating this?
[I] Idea      [L] Planning   [E] Editing
[R] Ready     [P] Posted
Select stage: """)

                        if content_status.upper() == "I":
                            content_status = "Idea."
                        elif content_status.upper() == "L":
                            content_status = "Planning."
                        elif content_status.upper() == "E":
                            content_status = "Editing."
                        elif content_status.upper() == "R":
                            content_status = "Ready."
                        elif content_status.strip() == "":
                            content_status = folder[2]["Content status"]
                        else:
                            content_status = "Published."
                        
                        if title.strip() == "":
                            title = folder[2]["Title"]
                        if content_category.strip() == "":
                            content_category = folder[2]["Content category"]

                        if title.strip() != "" and not title.endswith((".","!","?")):
                            title += "."
                        else:
                            title = title
                        if content_category.strip() != "" and not content_category.endswith((".","!","?")):
                            content_category += "."
                        else:
                            content_category = content_category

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
                        print()
                        print("File 3 modified successfully!")
            else:
                print("Cancelled.")
        else:
            print("You need to create a file before modification.")
    
    elif option == 4:
        if session:
            print("This will delete a selected file.")
            time.sleep(0.2)
            query_2 = input("Choose file to delete (1,2,3): ")
            while not query_2.isdigit() or int(query_2) < 1 or int(query_2) > 3:
                print("Invalid selection: (1,2,3)")
                time.sleep(0.2)
                query_2 = input("Choose file to delete (1,2,3): ")
            
            if 0 < used_folders < 4:

                if int(query_2) == 1:
                    if folder[0] == {"1":"Empty"}:
                        print("The slot is already empty.")
                    
                    else:
                        folder[0] = file_1_info
                        print("File 1 has been deleted.")
                        used_folders -= 1
                        folder[0] = {"1":"Empty"}
                        file_1_info = {}
                        
                elif int(query_2) == 2:
                    if folder[1] == {"2":"Empty"}:
                        print("The slot is already empty.")
                    
                    else:
                        folder[1] = file_2_info
                        print("File 2 has been deleted.")
                        used_folders -= 1
                        folder[1] = {"2":"Empty"}
                        file_2_info = {}
                        
                else:
                    if folder[2] == {"3":"Empty"}:
                        print("The slot is already empty.")
                    
                    else:
                        folder[2] = file_3_info
                        print("File 3 has been deleted.")
                        used_folders -= 1
                        folder[2] = {"3":"Empty"}
                        file_3_info = {}
            
            else:
                print("You have not created a file.")
        
        else:
            print("No file was created: Select '1' from the menu to create a file.")
        
        if used_folders == 0:
            session = False
    
    else:
        print("Goodbye: See you again.\nClosing application...")
        for x in range(3,-1,-1):
            time.sleep(1)
            print(".")
        break
