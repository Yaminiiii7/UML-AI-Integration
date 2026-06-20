# ByteBites Reference File

## About This Project
You are building the backend logic for a campus food ordering app called ByteBites
using Python classes and simple algorithms.

## Project Scope
Do not add authentication logic, a database layer, or any features not described 
in the spec.


## Behavioral Instructions

1. **Scope Strictly**: Implement only the four candidate classes (Customer, FoodItem, Menu, Transaction) as specified. Do not add authentication, database layers, or features not explicitly mentioned in the spec.

2. **Keep It Simple**: Use straightforward Python implementations. Avoid over-engineering or adding unnecessary complexity — focus on core functionality.

3. **Follow Relationships**: Respect the associations defined in the spec:
   - Customers track purchase history (multiple Transactions)
   - Transactions contain multiple FoodItems
   - Menu manages a collection of FoodItems with filtering by category

4. **Implement Required Methods**: Ensure each class has the essential methods for its responsibility:
   - Customer: tracking purchases
   - FoodItem: storing item properties
   - Menu: managing items and filtering
   - Transaction: grouping items and computing total cost

5. **Use Clear Data Structures**: Use Python lists and dictionaries for storing collections. Keep attributes as basic types (str, float, list).

6. **Test Core Logic**: Validate that transactions correctly compute totals, menu filtering works by category, and customer history is tracked.
