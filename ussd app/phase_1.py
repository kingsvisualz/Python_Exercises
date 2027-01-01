
# Phase 1 Goal: Core SIM State, Dialer Screen & Airtime Management (*310# & *311*PIN#)

# By the end of Phase 1, your app should boot up like an MTN phone dialer, remember your airtime balance in a JSON file, let you recharge with a voucher PIN, and check your balance.

import json

path = "/home/cosark/Desktop/kingsvisualzpython/PYTHON_EXERCISES/ussd app/ mtn_sim.json"
header = "MTN Nigeria || 5G LTE".center(45)
bar = "======================="
data_menu = [
    "1. Daily Plans",
    "2. Weekly Plans",
    "3. Monthly Plans",
    "0. Back / Cancel"
]

plans = [
    {"Daily Plans": [{"100MB": 100}, {"1GB": 350}]},
    {"Weekly Plans": [{"5GB": 500}, {"6GB": 1500}]},
    {"Monthly Plans": [{"3GB": 1200}, {"10GB": 3000}]}]

info = [
    {"phone numer": "0812_345_6789"},
    {"airtime": 0.0},
    {"data": 0},
    {"borrowed airtime": 0.0},
    {"used pins": [15161512646981237]}
    ]

pins = [
    {"100": {15161512646981237, 56513216586896415}},
    {"200": {54154165841651613, 23516854615356657}},
    {"500": {85465416584984516, 98654198654177983}},
    {"1000": {54564145432156415, 65165416854683465}}
        ]

try:
    with open(path, "r") as file:
        info = json.load(file)
except json.JSONDecodeError, FileNotFoundError:
    info = [
    {"phone numer": "0812_345_6789"},
    {"airtime": 0.0},
    {"data": 0},
    {"borrowed airtime": 0.0},
    {"used pins": []}
    ]

try:
    print(header)
    print(bar)
    print()
    prompt = ""

    while True:

        try:
            menu_option = input("Dial a prompt to continue (0 to exit): ").strip()
            if menu_option.startswith("*") and menu_option.endswith("#") and 0 < len(menu_option) and menu_option.count("#"):
                if len(menu_option) < 6:
                    prompt = menu_option[1:-1]
                    if not prompt.isnumeric():
                        raise ValueError
                    else:
                        prompt = int(prompt)
                elif len(menu_option) == 23 and menu_option.startswith("*311*"):
                    prompt = menu_option[5:-1]
                    if not prompt.isnumeric():
                        raise ValueError
                    else:
                        prompt = int(prompt)
                else:
                    raise ValueError
            else:
                raise ValueError
    
        except ValueError:
            print("Connection problem or invalid MMI code.\n")
            break

        if prompt == 310:
            print(f"Main Account Balance ₦{info[1]["airtime"]}")
            print(f"Data Balance {info[2]["data"]}MB")
            print(f"Borrowed Airtime owed (₦{info[3]["borrowed airtime"]}).\n") if info[3]["borrowed airtime"] != 0 else print("Borrowed Airtime owed (₦0.00).\n")

            with open(path, "w") as file:
                json.dump(info, file, indent=3)

        elif len(str(prompt)) == 17:
            if prompt not in info[4]["used pins"]:
                amount = 0
            else:
                print("Pin has been used.")
                break

            rand = [pin for items in pins for item in list(items.values()) for pin in item]
            tried = None

            if prompt in rand:
                if tried == True:
                    continue
                else:
                    for items in pins:
                        if tried == True:
                            continue
                        else:
                            for item in list(items.values()):
                                if tried == True:
                                    continue
                                else:
                                    if prompt in item:
                                        amount = (list(items.keys())).pop()
                                        items[amount].remove(prompt)
                                        info[4]["used pins"].append(prompt)

                                        print(f"Recharge of ₦{amount} was successful. New balance is {info[1]["airtime"] + float(amount)}")
                                        info[1]["airtime"] += float(amount)
                                        tried = True
                                        break
                    with open(path, "w") as file:
                        json.dump(info, file, indent=3)
            else:
                print("Pin doesn't exist")
                break

        elif prompt == 312:
            print(data_menu)
            while True:
                option = input("Dial a prompt to continue (0 to exit): ")
                if not option.isdecimal() and option not in [1,2,3,0]:
                    print("Invalid Input.")
                else:
                    if int(option) == 1:
                        
                    elif int(option) == 2:

                    elif int(option) == 3:

                    else:
                        print("Connection problem or Invalid MMI code")

        else:
            print("Invalid USSD code. Dial *310# for balance or *311*PIN# to recharge.")

except KeyboardInterrupt, SystemExit:
    print("Application wasn't shut down properly.")
    hard_shutdown = True
    print("Recovering files...")
    with open(path, "w") as file:
        json.dump(info, file, indent=3)
