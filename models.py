"""ByteBites backend domain models.

Implements the four classes from the UML design:
    Customer  — stores a name and a history of past transactions.
    FoodItem  — holds one item's name, price, category, and popularity rating.
    Menu      — keeps all food items and filters them by category.
    Transaction — links a customer to their selected items and totals the cost.

Relationships:
    Customer    o-- Transaction   (purchase history, 1-to-many)
    Transaction --> Customer      (each transaction knows its customer)
    Menu        o-- FoodItem      (manages available items, 1-to-many)
    Transaction o-- FoodItem      (selected items, shared with the menu)
"""

class Customer:
    """A ByteBites user, identified by name and tracked by purchase history."""

    def __init__(self, name):
        self.name = name
        self.purchase_history = []

    def add_purchase(self, transaction):
        """Record a completed transaction in the customer's history."""
        self.purchase_history.append(transaction)

    def get_purchase_history(self):
        """Return the list of the customer's past transactions."""
        return self.purchase_history


class FoodItem:
    """A single menu item with its name, price, category, and popularity."""

    def __init__(self, name, price, category, popularity_rating):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating
        self.times_ordered = 0

    def record_order(self):
        """Increment the running count of how many times this item was ordered."""
        self.times_ordered += 1

    def record_removal(self):
        """Decrement the order count when an item is removed from an order."""
        if self.times_ordered > 0:
            self.times_ordered -= 1

    def get_info(self):
        """Return a human-readable summary of the item."""
        return (f"{self.name} ({self.category}) - ${self.price:.2f}, "
                f"rating {self.popularity_rating}, ordered {self.times_ordered}x")


class Menu:
    """Holds all available food items and filters them by category."""

    def __init__(self):
        self.items = []

    def add_item(self, item):
        """Add a food item to the menu."""
        self.items.append(item)

    def remove_item(self, item):
        """Remove a food item from the menu."""
        self.items.remove(item)

    def filter_by_category(self, category):
        """Return all items belonging to the given category."""
        return [item for item in self.items if item.category == category]

    def filter_by_rating(self, min_rating):
        """Return all items with a popularity rating of at least min_rating."""
        return [item for item in self.items if item.popularity_rating >= min_rating]

    def get_all_items(self):
        """Return the full list of food items on the menu."""
        return self.items

    def most_popular(self):
        """Return menu items ranked by how many times they've been ordered (most first)."""
        return sorted(self.items, key=lambda item: item.times_ordered, reverse=True)


class Transaction:
    """Groups the selected items from a single order and totals their cost."""

    def __init__(self, customer):
        self.customer = customer
        self.items = []
        self.total_cost = 0.0

    def add_item(self, item):
        """Add a selected food item to the transaction."""
        self.items.append(item)
        item.record_order()
        self.total_cost = self.compute_total_cost()

    def remove_item(self, item):
        """Remove a selected food item from the transaction."""
        self.items.remove(item)
        item.record_removal()
        self.total_cost = self.compute_total_cost()

    def compute_total_cost(self):
        """Return the total cost of all items in the transaction."""
        return sum(item.price for item in self.items)

    def get_receipt(self):
        """Return a human-readable receipt for the transaction."""
        lines = [f"Receipt for {self.customer.name}", "-" * 24]
        lines.extend(item.get_info() for item in self.items)
        lines.append("-" * 24)
        lines.append(f"Total: ${self.compute_total_cost():.2f}")
        return "\n".join(lines)