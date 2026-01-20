def start(store):
    """
    Starts the interactive store menu for the user.
    """
    while True:
        print("\n--- Store Menu ---")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            list_products(store)

        elif choice == "2":
            show_total_quantity(store)

        elif choice == "3":
            make_order(store)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")

def list_products(store):
    """Displays all active products in the store."""
    print("\nAvailable Products:")
    for product in store.get_all_products():
        print(product.show())

def show_total_quantity(store):
    """Displays the total quantity of all products in the store."""
    print(f"\nTotal quantity in store: {store.get_total_quantity()}")

def main():
    """Main entry point of the application."""
    product_list = [
        Product("MacBook Air M2", price=1450, quantity=100),
        Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        Product("Google Pixel 7", price=500, quantity=250),
    ]

    best_buy_store = Store(product_list)
    start(best_buy_store)


if __name__ == "__main__":
    main()