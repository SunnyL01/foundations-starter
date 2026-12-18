# CSC110 Final Project
# Homework Topic: Lists
# Project: Mini Shopping Cart
# Example Solution

def add_item(cart):
    """Add an item to the shopping cart."""
    item = input("Enter an item to add: ")
    
    # Do not add an empty item.
    if item != "":
        cart.append(item)
        print(item, "added.")
    else:
        print("Item cannot be empty.")


def remove_item(cart):
    """Remove an item from the shopping cart."""
    item = input("Enter an item to remove: ")
    
    # Check whether the item exists before removing it.
    if item in cart:
        cart.remove(item)
        print(item, "removed.")
    else:
        print("Item not found.")


def display_cart(cart):
    """Display the items in the shopping cart."""
    if len(cart) == 0:
        print("Your cart is empty.")
    else:
        print("Your shopping cart:")
        
        # Display each item on a separate line.
        for item in cart:
            print(item)

def main():
    """Run the shopping cart program."""
    cart = []
    
    print("Welcome to the Mini Shopping Cart.")
    
    # Repeat the menu until the user chooses to quit.
    while True:
        print("\n1. Add item")
        print("2. Remove item")
        print("3. View shopping cart")
        print("4. Quit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_item(cart)
        elif choice == "2":
            remove_item(cart)
        elif choice == "3":
            display_cart(cart)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")
    
    
main()
