# movies = [
#     {"title": "Jagun Jagun", "rating": 8.5, "ticket_price": 4500},
#     {"title": "Anikulapo", "rating": 7.9, "ticket_price": 4000},
#     {"title": "Gangs of Lagos", "rating": 6.8, "ticket_price": 3500},
#     {"title": "Brotherhood", "rating": 8.2, "ticket_price": 5000}
# ]
# # Write one single-line comprehension to create a list of movie titles that have a "rating" of 8.0 or higher (>= 8.0).
# # (Expected output: ['Jagun Jagun', 'Brotherhood'])

# movie = [movie["title"] for movie in movies if movie["rating"] >= 8.0]

# print(movie)


# drivers = [
#     {"name": "Chinedu", "trips": 42, "rating": 4.9, "active": True},
#     {"name": "Bola", "trips": 15, "rating": 4.5, "active": False},
#     {"name": "Emeka", "trips": 60, "rating": 4.8, "active": True},
#     {"name": "Zainab", "trips": 28, "rating": 4.2, "active": True}
# ]


# # Question 1 (List Comprehension):
# # Create a list called active_drivers containing the names of drivers where "active" is True.
# # (Expected output: ['Chinedu', 'Emeka', 'Zainab'])

# # Question 2 (Dict Comprehension):
# # Create a dictionary called trip_counts mapping name: trips for all drivers (no if filter needed).
# # (Expected output: {'Chinedu': 42, 'Bola': 15, 'Emeka': 60, 'Zainab': 28})

# # Question 3 (Boss Level — Dict Comprehension + Filter):
# # Create a dictionary called top_bonuses mapping name: trips * 100 (calculating a ₦100 bonus per trip!) ONLY for drivers who have a "rating" of 4.8 or higher (>= 4.8).
# # (Expected output: {'Chinedu': 4200, 'Emeka': 6000})

# acive_drivers = [driver["name"] for driver in drivers if driver["active"]]
# print(acive_drivers)

# trip_counts = {trip_count["name"]: trip_count["trips"] for trip_count in drivers}
# print(trip_counts)

# top_bonuses = {top_bonus["name"]: (top_bonus["trips"] * 100) for top_bonus in drivers if top_bonus["active"] and top_bonus["rating"] >= 4.8}
# print(top_bonuses)


# transactions = [
#     {"tx_id": "PHC-2026-001", "user": "Ada", "amount": 15000, "status": "success", "coords": (4.8156, 7.0498)},
#     {"tx_id": "LAG-2026-002", "user": "Tunde", "amount": 5000, "status": "failed", "coords": (6.5244, 3.3792)},
#     {"tx_id": "PHC-2026-003", "user": "Ada", "amount": 25000, "status": "success", "coords": (4.8242, 6.9936)},
#     {"tx_id": "PHC-2026-004", "user": "Chidi", "amount": 8000, "status": "success", "coords": (4.7774, 7.0134)},
#     {"tx_id": "ABJ-2026-005", "user": "Ngozi", "amount": 40000, "status": "pending", "coords": (9.0765, 7.3986)}
# ]

# Question 1 (Set Comprehension — Unique Users):
# Create a set called successful_users containing the unique usernames of everyone with "status" == "success". (Remember: sets use {} without a colon, so "Ada" won't appear twice!)
# (Expected output: {'Ada', 'Chidi'})

# Question 2 (String Slicing + List Comprehension):
# Create a list called phc_transactions containing the "tx_id" of transactions that happened in Port Harcourt—meaning the first 3 characters of "tx_id" equal "PHC" (tx["tx_id"][0:3] == "PHC").
# (Expected output: ['PHC-2026-001', 'PHC-2026-003', 'PHC-2026-004'])

# Question 3 (Tuple as Key — Dict Comprehension):
# Create a dictionary called pin_amounts mapping coords: amount for all transactions. (Since coords is a locked tuple, Python lets you use it directly as a dictionary key!)
# (Expected output: {(4.8156, 7.0498): 15000, (6.5244, 3.3792): 5000, ...})

# Question 4 (Final Boss — Math + Multiple Conditions):
# Create a dictionary called vip_cashback mapping tx_id: amount * 0.05 (a 5% cashback reward) ONLY for transactions where "status" == "success" AND "amount" >= 10000.
# (Expected output: {'PHC-2026-001': 750.0, 'PHC-2026-003': 1250.0})

# successful_users = {transaction["user"] for transaction in transactions if transaction["status"] == "success" }
# print(successful_users)

# phc_transactions = [transaction["tx_id"] for transaction in transactions if transaction["tx_id"][:3] == "PHC"]
# print(phc_transactions)

# pin_amounts = {transaction["coords"]: transaction["amount"] for transaction in transactions}
# print(pin_amounts)

# vip_cashback = {transaction["tx_id"]: transaction["amount"] * 0.05 for transaction in transactions if transaction["status"] == "success" and transaction["amount"] >= 10_000}
# print(vip_cashback)

# customers = [
#     {
#         "name": "Ada",
#         "vip": True,
#         "orders": [
#             {"item": "Bole & Fish", "price": 4500, "delivered": True},
#             {"item": "Chapman", "price": 1500, "delivered": True}
#         ]
#     },
#     {
#         "name": "Tunde",
#         "vip": False,
#         "orders": [
#             {"item": "Jollof Rice", "price": 2500, "delivered": False}
#         ]
#     },
#     {
#         "name": "Chidi",
#         "vip": True,
#         "orders": [
#             {"item": "Pepper Soup", "price": 3000, "delivered": True},
#             {"item": "Bole & Fish", "price": 4500, "delivered": True},
#             {"item": "Malt", "price": 800, "delivered": False}
#         ]
#     }
# ]


# Question 1 (Nested List Comprehension — Flattening):
# Create a list called all_delivered_items containing the "item" names of all orders across all customers where "delivered" is True.
# (Expected output: ['Bole & Fish', 'Chapman', 'Pepper Soup', 'Bole & Fish'])

# Question 2 (Nested Set Comprehension — Unique Dishes):
# Create a set called unique_vip_dishes containing the unique "item" names ordered by customers where "vip" is True (regardless of whether it was delivered yet).
# (Expected output: {'Bole & Fish', 'Chapman', 'Pepper Soup', 'Malt'})

# Question 3 (Final Boss — Dict Comprehension + sum()):
# Create a dictionary called customer_totals mapping name: total_spent for all customers, where total_spent is the sum of "price" for all their "delivered": True orders. (Hint: You can put a list comprehension inside sum([...]) as the dictionary value!)
# (Expected output: {'Ada': 6000, 'Tunde': 0, 'Chidi': 7500})

# all_delivered_items = [order["item"] for customer in customers for order in customer["orders"] if order["delivered"]]
# print(all_delivered_items)

# unique_vip_dishes = {order["item"] for customer in customers for order in customer["orders"] if customer["vip"]}
# print(unique_vip_dishes)

# customer_totals = {customer["name"]: sum(order["price"] for order in customer["orders"] if order["delivered"]) for customer in customers }
# print(customer_totals)

payments = [
    {"id": "TX-01", "amount": "5000"},
    {"id": "TX-02", "amount": "invalid"},
    {"id": "TX-03"},
    {"id": "TX-04", "amount": "12000"}
]

for payment in payments:
    try:
        payment = int(payment["amount"])
        print(f"{payment} conversion to integer successful.")
    except ValueError:
        print("There's no phone number there.")
    except KeyError:
        print("Bro there's no amount key.")
    finally:
        print("Done")