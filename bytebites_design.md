# ByteBites UML Class Diagram

```mermaid
classDiagram
    class Customer {
        -name: str
        -purchase_history: list~Transaction~
        +add_purchase(transaction: Transaction) None
        +get_purchase_history() list~Transaction~
    }

    class FoodItem {
        -name: str
        -price: float
        -category: str
        -popularity_rating: float
        +get_info() str
    }

    class Menu {
        -items: list~FoodItem~
        +add_item(item: FoodItem) None
        +remove_item(item: FoodItem) None
        +filter_by_category(category: str) list~FoodItem~
        +get_all_items() list~FoodItem~
    }

    class Transaction {
        -items: list~FoodItem~
        +add_item(item: FoodItem) None
        +compute_total_cost() float
    }

    Customer "1" o-- "*" Transaction : has history of
    Menu "1" o-- "*" FoodItem : manages
    Transaction "1" o-- "*" FoodItem : contains
```

## Key Relationships

- **Customer → Transaction** (1-to-many, aggregation): A customer keeps a history of multiple transactions. The link is one-directional — a transaction does not need to know its customer.
- **Menu → FoodItem** (1-to-many, aggregation): The menu holds references to all available food items; the same items are referenced elsewhere and are not owned/destroyed by the menu.
- **Transaction → FoodItem** (1-to-many, aggregation): A transaction holds references to the selected food items (shared with the menu).

## Class Descriptions

### Customer
Represents a user of the ByteBites app. Stores the customer's name and a history of their transactions, which provides the data needed to confirm they are a returning/real user.

### FoodItem
Represents an individual menu item with its properties: name, price, category, and popularity rating.

### Menu
Manages the full collection of food items and provides filtering by category (e.g., "Drinks", "Desserts").

### Transaction
Groups the selected items from a single order and computes the total cost on demand via `compute_total_cost()` (no cached total to keep in sync).
