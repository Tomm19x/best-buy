# Store Application (Python)

## Description
This project implements a simple **store management application in Python**.  
Users can view available products, check the total quantity in the store, and place orders using a text-based menu.

The application demonstrates core **object-oriented programming concepts**, including:
- Classes and inheritance
- Encapsulation using getters and setters
- Input validation
- Exception handling

---

## Project Structure

├── products.py # Contains Product and NonStockedProduct classes
├── store.py # Contains the Store class
├── main.py # Starts the application and handles user interaction
└── README.md


---

## Classes

### Product
Represents a physical product with a limited stock quantity.

**Attributes:**
- `name` – name of the product  
- `price` – price of the product  
- `quantity` – available stock  
- `active` – indicates whether the product is active  

**Methods:**
- `buy(quantity)` – purchases a given quantity
- `set_quantity(quantity)` – updates the quantity with validation
- `get_quantity()` – returns the current quantity
- `activate()` / `deactivate()` – activates or deactivates the product
- `show()` – returns a formatted product description

---

### NonStockedProduct
Subclass of `Product` representing a digital product without stock.

**Special behavior:**
- Quantity is always `0`
- Quantity cannot be modified
- Purchasing does not affect stock

---

### Store
Manages a list of products and handles orders.

**Responsibilities:**
- Add and remove products
- Return all active products
- Calculate total quantity in stock
- Process customer orders

The constructor validates that all provided items are instances of `Product`.

---

## User Menu

The application provides an interactive menu with the following options:

1. List all products in the store  
2. Show total quantity in store  
3. Make an order  
4. Quit the application  

Users select products by number and enter the desired quantity.

---

## Running the Application

Example setup in `main.py`:

```python
from products import Product, NonStockedProduct
from store import Store
from menu import start

products = [
    Product("Laptop", 999.99, 5),
    Product("Mouse", 25.50, 10),
    NonStockedProduct("E-Book", 9.99)
]

store = Store(products)
start(store)
