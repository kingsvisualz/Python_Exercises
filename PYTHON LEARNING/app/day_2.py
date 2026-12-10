print("""
-----------------------------------------------------
        Kings Visualz — Creator Command Centre
-----------------------------------------------------
        Welcome, We are glad to have you here!
""")

# 1. Start a new content session
# 2. View current session
# 3. Change session details
# 4. End current session
# 5. Exit application
menu = """
1. Start a new content session
2. View current session
3. Change session details
4. End current session
5. Exit application
"""
print(menu)
option = input("Enter a number to continue: ")

while not option.isdigit():
    print("Error: Enter a number from 1-5 to continue: ")
    break
option = int(option)
while option < 1 or option > 5:
    print("Error: Enter a number from 1-5 to continue: ")
    break

while option == 1:
    print("Creating new session...")
    title = input("Enter content title: ")
    platform = input("Enter the platform: ")
    content_category = input("Enter the content category: ")
    content_status = input("Enter the content status: ")
    session = True
    
    print(menu)
    option = input("Enter a number to continue: ")
    while not option.isdigit():
        print("Error: Enter a number from 1-5 to continue: ")
        break
    option = int(option)
    while option < 1 or option > 5:
        print("Error: Enter a number from 1-5 to continue: ")
        break
    
    while option == 2:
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
            break
        else:
            print("No active session!")
            
# - Allow the user to modify the details of an existing session.
# - Do not allow this operation when there is no active session.
    while option == 3:
        print("Modifying previous session...")
        title = input("Enter content title: ")
        platform = input("Enter the platform: ")
        content_category = input("Enter the content category: ")
        content_status = input("Enter the content status: ")
        session = True
    
#   **7. End Current Session**
# - Allow the user to end an active session.
# - Handle the situation where no session exists.

    while option == 4:
        print("Session ended.")
        session = False