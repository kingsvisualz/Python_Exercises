import time
print("""
-----------------------------------------------------
        Kings Visualz — Creator Command Centre
-----------------------------------------------------
      Turn ideas into reality. Let's get to work!
""")
# - IDEA
# - PLANNING
# - EDITING
# - READY
# - PUBLISHED
menu = """
1. Start a new content session
2. View current session
3. Change session details
4. End current session
5. Exit application
"""
title = None
platform = None
content_category = None
content_status = None
session = False
sessions = []

while True:
    time.sleep(1)
    print(menu)
    time.sleep(0.2)
    option = input("Enter a number to continue: ")
    while not option.isdigit() or int(option) > 5 or int(option) < 1:
        print("Error: Enter a number from 1-5 to continue: ")
        time.sleep(0.2)
        option = input("Enter a number to continue: ")
    option = int(option)

    if option == 1:
        if not session:
            print("Creating new session...")
            time.sleep(1)
            title = input("Enter content title: ")
            time.sleep(0.2)
            while title.strip() == "":
                print("You haven't entered anything.")
                title = input("Enter content title: ")
            platform = input("Enter the platform: ")
            time.sleep(0.2)
            while platform.strip() == "":
                print("You haven't entered anything.")
                platform = input("Enter the platform: ")
            content_category = input("Enter the content category: ")
            time.sleep(0.2)
            while content_category.strip() == "":
                print("You haven't entered anything.")
                content_category = input("Enter the content category: ")       
            content_status = input("""
Enter the content status:
'I' for Idea.
'L' for Planning.
'E' for Editing.
'R' for Ready.
'P' for Published.
""")
            while content_status.upper() not in ["I","L","E","R","P"]:
                print("Invalid input: Try again. ")
                content_status = input("""
            Enter the content status:
            'I' for Idea.
            'L' for Planning.
            'E' for Editing.
            'R' for Ready.
            'P' for Published.
            """)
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
            print("Session created successfully!")
            session = True
            session_info = {
            "Title" : title,
            "Platform" : platform,
            "Content category" : content_category,
            "Content status" : content_status
            }
            sessions += session_info
        else:
            query = input("This will overwrite your first session. Do you want to proceed? ('Y'/'N'): ")
            while query.upper() not in ["Y","N"]:
                print("Invalid input: Select ('Y' or 'N'): ")
                query = input("This will overwrite your first session. Do you want to proceed? ('Y'/'N'): ")
            if query.upper() == "Y":
                print("Creating new session...")
                time.sleep(1)
                title = input("Enter content title: ")
                time.sleep(0.2)
                while title.strip() == "":
                        print("You haven't entered anything.")
                        title = input("Enter content title: ")
                platform = input("Enter the platform: ")
                time.sleep(0.2)
                while platform.strip() == "":
                        print("You haven't entered anything.")
                        platform = input("Enter the platform: ")
                content_category = input("Enter the content category: ")
                time.sleep(0.2)
                while content_category.strip() == "":
                        print("You haven't entered anything.")
                        content_category = input("Enter the content category: ")
                content_status = input("Enter the content status: ")
                time.sleep(0.2)
                while content_status.strip() == "":
                        print("You haven't entered anything.")
                        content_status = input("Enter the content status: ")
                time.sleep(1)
                print("Session created successfully!")
                session = True
                session_info = {
                "Title" : title,
                "Platform" : platform,
                "Content category" : content_category,
                "Content status" : content_status
                }
  
    elif option == 2 :
        if session:
            print(f"""
-----------------------------------------------------
                  Session Details
-----------------------------------------------------
Title: {title}
Platform: {platform}
Content Category: {content_category}
Content Status: {content_status}
-----------------------------------------------------
                  Session Details
-----------------------------------------------------
""")
        else:
            print("No active session: Create a session to view (1).")
 
    elif option == 3:
        if session:
            query_1 = input("This will overwrite your first session. Do you want to proceed? ('Y'/'N'): ")
            while query_1.upper() not in ["Y","N"]:
                print("Invalid input: Select ('Y' or 'N'): ")
                query_1 = input("This will overwrite your first session. Do you want to proceed? ('Y'/'N'): ")
            if query_1.upper() == "Y":
                print("Modifying previous session...")
                time.sleep(1)
                title = input("Enter content title: ")
                time.sleep(0.2)
                while title.strip() == "":
                    print("You haven't entered anything.")
                    title = input("Enter content title: ")
                platform = input("Enter the platform: ")
                time.sleep(0.2)
                while platform.strip() == "":
                    print("You haven't entered anything.")
                    platform = input("Enter the platform: ")
                content_category = input("Enter the content category: ")
                time.sleep(0.2)
                while content_category.strip() == "":
                    print("You haven't entered anything.")
                    content_category = input("Enter the content category: ")
                content_status = input("""
    Enter the content status:
    'I' for Idea.
    'L' for Planning.
    'E' for Editing.
    'R' for Ready.
    'P' for Published.
    """)
                while content_status.upper() not in ["I","L","E","R","P"]:
                    print("Invalid input: Try again. ")
                    content_status = input("""
                Enter the content status:
                'I' for Idea.
                'L' for Planning.
                'E' for Editing.
                'R' for Ready.
                'P' for Published.
                """)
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
                print("Session modified successfully!")
                session = True
                session_info = {
                "Title" : title,
                "Platform" : platform,
                "Content category" : content_category,
                "Content status" : content_status
                }
        else:
            print("You need to create a session before modification.")
        
    elif option == 4:
        if session:
            query_2 = input("This will delete your first session. Do you want to proceed? ('Y'/'N'): ")
            while query_2.upper() not in ["Y","N"]:
                print("Invalid input: Select ('Y' or 'N'): ")
                query_2 = input("This will delete your first session. Do you want to proceed? ('Y'/'N'): ")
            if query_2.upper() == "Y":
                print("Session ended.")
                title = None
                platform = None
                content_category = None
                content_status = None
                session = False
                session_info = None
        else:
            print("No session was created.")
            
    else:
        print("Goodbye: See you again. ")
        break