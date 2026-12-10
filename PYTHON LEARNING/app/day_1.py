import time
print("""
-----------------------------------------------------
        Kings Visualz — Creator Command Centre
-----------------------------------------------------
      Turn ideas into reality. Let's get to work!
""")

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
session_info = {}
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
        if len(sessions) < 4:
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
            "Title": title,
            "Platform": platform,
            "Content category": content_category,
            "Content status": content_status
            }
            sessions += [session_info]
        else:
            print("Max number session reached. Press 4 to end some and create space: ")
  
    elif option == 2:
        if session:
            session_query = input("Select the session you would like to view (1,2,3):")
            while session_query.isdigit() or int(session_query) >= 1 or int(session_query) <= 3:
                if int(session_query) == 1:
                    sessions += [session_info]
                    print("""
-----------------------------------------------------
                 Session 1 Details
-----------------------------------------------------""")
                    print("Title:", sessions[0]["Title"])
                    print("Platform:", sessions[0]["Platform"])
                    print("Content Category:", sessions[0]["Content category"])
                    print("Content Status:", sessions[0]["Content status"])
                    print("""
-----------------------------------------------------
                 Session 1 Details
-----------------------------------------------------
""")
                    break
                elif int(session_query) == 2:
                    sessions += [session_info]
                    print("""
-----------------------------------------------------
                 Session 2 Details
-----------------------------------------------------""")
                    print("Title:", sessions[1]["Title"])
                    print("Platform:", sessions[1]["Platform"])
                    print("Content Category:", sessions[1]["Content category"])
                    print("Content Status:", sessions[1]["Content status"])
                    print("""
-----------------------------------------------------
                 Session  2 Details
-----------------------------------------------------
""")
                    break
                elif int(session_query) == 3:
                    sessions += [session_info]
                    print(f"""
-----------------------------------------------------
                 Session 3 Details
-----------------------------------------------------
""")
                    print("Title:", sessions[2]["Title"])
                    print("Platform:", sessions[2]["Platform"])
                    print("Content Category:", sessions[2]["Content category"])
                    print("Content Status:", sessions[2]["Content status"])
                    print("""
-----------------------------------------------------
                 Session 3 Details
-----------------------------------------------------
""")
                    break
            else:
                print("Invalid input: Try again.")
                session_query = input("Select the session you would like to view (1,2,3):")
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
                sessions[0] = [session_info]
        else:
            print("You need to create a session before modification.")
        
    elif option == 4:
        if session:
            print("This will delete your selected session.")
            query_2 = input("Choose session to delete (1,2,3): ")
            while not query_2.isdigit() or int(query_2) < 1 or int(query_2) > 3:
                print("Invalid selection: (1,2,3)")
                query_2 = input("Choose session to delete (1,2,3): ")
            else:
                if int(query_2) == 1:
                    sessions += [session_info]
                    print("Session 1 ended.")
                    sessions[0]["Title"] = "Empty: Create a new session to fill."
                    sessions[0]["Platform"] = "Empty: Create a new session to fill."
                    sessions[0]["Content category"] = "Empty: Create a new session to fill."
                    sessions[0]["Content status"] = "Empty: Create a new session to fill."
                    
                elif int(query_2) == 2:
                    sessions += [session_info]
                    print("Session 2 ended.")
                    sessions[1]["Title"] = "Empty: Create a new session to fill."
                    sessions[1]["Platform"] = "Empty: Create a new session to fill."
                    sessions[1]["Content category"] = "Empty: Create a new session to fill."
                    sessions[1]["Content status"] = "Empty: Create a new session to fill."
                    
                else:
                    sessions += [session_info]
                    print("Session 3 ended.")
                    sessions[2]["Title"] = "Empty: Create a new session to fill."
                    sessions[2]["Platform"] = "Empty: Create a new session to fill."
                    sessions[2]["Content category"] = "Empty: Create a new session to fill."
                    sessions[2]["Content status"] = "Empty: Create a new session to fill."

        else:
            print("No session was created.")
            
    else:
        print("Goodbye: See you again. ")
        break