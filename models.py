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

    def get_info(self):
        """Return a human-readable summary of the item."""
        return f"{self.name} ({self.category}) - ${self.price:.2f}, rating {self.popularity_rating}"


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

    def get_all_items(self):
        """Return the full list of food items on the menu."""
        return self.items


class Transaction:
    """Groups the selected items from a single order and totals their cost."""

    def __init__(self, customer):
        self.customer = customer
        self.items = []
        self.total_cost = 0.0

    def add_item(self, item):
        """Add a selected food item to the transaction."""
        self.items.append(item)
        self.total_cost = self.compute_total_cost()

    def remove_item(self, item):
        """Remove a selected food item from the transaction."""
        self.items.remove(item)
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