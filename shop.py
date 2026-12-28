# Create a file shop.py and print a welcome message with the shop's name.
shop_name = 'Mama Mboga Shop Assistant'
print(f"Welcome to {shop_name}")

#Store 5 items and their prices in variables (e.g. sukuma 20, tomatoes 10, onions 15). Print each one as Sukuma: KES 20.
sukuma, tomatoes, onions, potatoes, carrots = (20, 10, 15, 50, 30)
total = sukuma + tomatoes + onions + potatoes + carrots

print(f"Sukuma: KES {sukuma}")
print(f"Tomatoes: KES {tomatoes}")
print(f"Onions: KES {onions}")
print(f"Potatoes: KES {potatoes}")
print(f"Carrots: KES {carrots}")
print(f"Total: KES {total}")


# Ask the customer for their name and greet them, e.g. Karibu, Amina!
customer_name = input("What is your good name: ")
print(f"Karibu {customer_name}")

# Ask which item they want and how many. Work out the total and print it.

purchased_item = input("What would you like to buy today (sukuma, tomatoes, onions, potatoes, carrots): ").lower().strip()

if purchased_item == "sukuma":
    price = 20
elif purchased_item == "tomatoes":
    price = 10
elif purchased_item == "onions":
    price = 15
elif purchased_item == "potatoes":
    price = 50
elif purchased_item == "carrots":
    price = 30
else:
    print("Please select from the items above.")
    price = None

if price is not None:
    quantity = int(input("How many pcs would you like to buy: "))
    total_cost = price * quantity
    print(f"Total cost: {total_cost}")