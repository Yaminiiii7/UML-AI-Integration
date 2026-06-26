"""Sample usage of the ByteBites domain models."""

from models import Customer, FoodItem, Menu, Transaction


# --- Build the menu ---
burger = FoodItem("Spicy Burger", 8.50, "Mains", 4.7)
soda = FoodItem("Large Soda", 2.00, "Drinks", 4.2)
juice = FoodItem("Fresh Juice", 3.25, "Drinks", 4.5)
cookie = FoodItem("Choc Chip Cookie", 1.75, "Desserts", 4.9)

menu = Menu()
for item in (burger, soda, juice, cookie):
    menu.add_item(item)

# --- Browse / filter the menu ---
print("Full menu:")
for item in menu.get_all_items():
    print("  " + item.get_info())

print("\nDrinks only:")
for item in menu.filter_by_category("Drinks"):
    print("  " + item.get_info())

# --- A customer places an order ---
alice = Customer("Alice")

order = Transaction(alice)
order.add_item(burger)
order.add_item(soda)
order.add_item(cookie)

alice.add_purchase(order)

print("\n" + order.get_receipt())
print(f"\n{alice.name}'s purchase history: {len(alice.get_purchase_history())} transaction(s)")
