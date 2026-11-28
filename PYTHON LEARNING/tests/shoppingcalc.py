import sys ; import math

# Build a simple shopping calculator.

# Your program should:
# 1. Ask for the name of an item.
# 2. Ask for its price.
# 3. Ask for the quantity.
# 4. Calculate the total cost.
# 5. Apply a 10% discount if the total is at least ₦50,000.
# 6. Display the original price, discount and final amount.
# 7. Use a conditional expression to determine whether the customer qualifies for a discount.


print("""
=======================================================
                  SHOP CALCULATOR
=======================================================
""")
item_name = input("Enter item name: ")
price = float(input("Enter item price: "))
quantity = float(input("Enter the quantity you want to buy: "))
total_price = (price * quantity)

if total_price >= 50000:
    total_cost = (total_price) - ((10 / 100) * total_price)
    Discount = "10%"
    print(f"""
You purchased {quantity}pcs of {item_name.title()}.
Price per item: ${price}.
Discount: {Discount}.
Final price: ${total_cost}.
    """)
else:
    total_cost = total_price
    print(f"""
You purchased {quantity}pcs of {item_name.title()}.
Price per item: ${price}.
Total price: ${total_cost}.
    """)
print("""
=======================================================
             THANK YOU FOR SHOPPING WITH US
=======================================================
""")