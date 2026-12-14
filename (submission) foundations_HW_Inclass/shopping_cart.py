# CSC110 Final Project
# Homework Topic: Lists
# Project: Mini Shopping Cart

def add_item(cart):
    """Add an item to the shopping cart."""
    item = input("Enter an item to add: ")
    cart.append(item)
    print(item, "added.")

def remove_item(cart):
    """Remove an item from the shopping cart."""
    item = input("Enter an item to remove: ")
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
        print("Your shopping cart: ")
        for item in cart:
            print(item)

def main():
    """Run the shopping cart program."""
    cart = []
    
    add_item(cart)
    add_item(cart)
    display_cart(cart)
    remove_item(cart)
    display_cart(cart)
    
main()
