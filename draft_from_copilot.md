# ByteBites UML Class Diagram

```mermaid
classDiagram
    class Customer {
        -name: str
        -purchase_history: List~Transaction~
        +add_purchase(transaction: Transaction): void
        +get_purchase_history(): List~Transaction~
    }
    
    class FoodItem {
        -name: str
        -price: float
        -category: str
        -popularity_rating: float
        +get_info(): str
    }
    
    class Menu {
        -items: List~FoodItem~
        +add_item(item: FoodItem): void
        +remove_item(item: FoodItem): void
        +filter_by_category(category: str): List~FoodItem~
        +get_all_items(): List~FoodItem~
    }
    
    class Transaction {
        -customer: Customer
        -items: List~FoodItem~
        -total_cost: float
        +add_item(item: FoodItem): void
        +remove_item(item: FoodItem): void
        +compute_total_cost(): float
        +get_receipt(): str
    }
    
    Customer "1" --> "*" Transaction : makes
    Transaction "*" --> "*" FoodItem : contains
    Menu "1" --> "*" FoodItem : manages
```

## Key Relationships

- **Customer → Transaction** (1-to-many): A customer can have multiple transactions in their purchase history
- **Transaction → FoodItem** (many-to-many): A transaction contains multiple food items, and an item can appear in multiple transactions
- **Menu → FoodItem** (1-to-many): The menu manages a collection of all available food items

## Class Descriptions

### Customer
Represents a user of the ByteBites app. Tracks their identity and purchase history to verify they are real users.

### FoodItem
Represents an individual menu item with its properties (name, price, category, and popularity rating).

### Menu
Manages the full collection of food items and provides filtering capabilities by category (e.g., "Drinks", "Desserts").

### Transaction
Groups selected items from a single customer order and computes the total cost.
