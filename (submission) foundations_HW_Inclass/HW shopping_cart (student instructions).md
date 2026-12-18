# Homework Assignment — Mini Shopping Cart

**Topic:** Lists

## Introduction
- For this homework, you will create a shopping cart using Python lists. Users will be able to add items, remove items, and view the contents of their shopping cart through an interactive menu.
- This assignment will help you practice storing, accessing, and updating information in a list.

## Learning Outcomes

By the end of this homework, you should be able to:
1. Use Python list methods to add and remove items from a list.
2. Write functions that access, update, and display information stored in a list.

## Getting Started
- Open `HW shopping_cart (starter).py` in Thonny.
- Complete the parts marked with TODO. Replace the `pass` statements and the temporary `break` in `main()` with your own code. Write a docstring for each function.
- You may use different approaches as long as your program meets the requirements.
- Keep the same cart list throughout the program. Do not create a new cart each time an option is selected.

## Task 1: Add an Item

Complete the add_item(cart) function.

Your function should:
1. Ask the user to enter an item.
2. Check whether the input is an empty string.
3. If the input is not empty, add the item to the shopping cart using append().
4. Print a message confirming that the item was added.
5. If the input is empty, print Item cannot be empty. without changing the cart.

For example:

```text
Enter an item to add: Apple
Apple added.
```

If the user does not enter anything:

```text
Enter an item to add:
Item cannot be empty.
```

The cart may contain more than one copy of the same item.

## Task 2: Remove an Item

Complete the remove_item(cart) function.

Your function should:
1. Ask the user which item they want to remove.
2. Check whether the item exists in the shopping cart.
3. If the item exists, remove it using remove() and print a confirmation message.
4. If the item does not exist, print Item not found. without changing the cart.

For example:

```text
Enter an item to remove: Apple
Apple removed.
```

If the item does not exist:

```text
Enter an item to remove: Banana
Item not found.
```

If the cart contains multiple copies of an item, remove only one copy at a time.

Item names are case-sensitive. For example, Apple and apple are treated as different items.

## Task 3: Display the Shopping Cart

Complete the display_cart(cart) function.

Your function should:
1. Check whether the shopping cart is empty.
2. If the cart is empty, print Your cart is empty.
3. Otherwise, print Your shopping cart: and display each item on a separate line.

For example:

```text
Your shopping cart:
Apple
Milk
Bread
```

The items should be displayed in the same order they appear in the list.

## Task 4: Complete the Interactive Menu

Complete the missing part of the main() function.

An empty shopping cart and a while loop have already been provided.

Remove the temporary `break` before writing your menu conditionals.

The menu should allow the user to choose from four options:

```text
1. Add item
2. Remove item
3. View shopping cart
4. Quit
```

Your program should:
1. Call add_item(cart) when the user enters 1.
2. Call remove_item(cart) when the user enters 2.
3. Call display_cart(cart) when the user enters 3.
4. Print Goodbye! and stop the loop when the user enters 4.
5. Print Invalid option. if the user enters anything else.

The menu should repeat until the user chooses to quit.

## Example Output

```text
Welcome to the Mini Shopping Cart.
1. Add item
2. Remove item
3. View shopping cart
4. Quit
Choose an option: 1
Enter an item to add: Apple
Apple added.
1. Add item
2. Remove item
3. View shopping cart
4. Quit
Choose an option: 3
Your shopping cart:
Apple
1. Add item
2. Remove item
3. View shopping cart
4. Quit
Choose an option: 2
Enter an item to remove: Apple
Apple removed.
1. Add item
2. Remove item
3. View shopping cart
4. Quit
Choose an option: 3
Your cart is empty.
1. Add item
2. Remove item
3. View shopping cart
4. Quit
Choose an option: 4
Goodbye!
```

## Testing Your Program

Test your program using the following situations.

| Test | Expected Behavior |
| --- | --- |
| View an empty cart | Display an empty cart message. |
| Add an item | Add the item to the list. |
| Add an empty item | Display an error message without changing the list. |
| Add multiple items | Store and display all the items in order. |
| Remove an existing item | Remove the item from the list. |
| Remove an item that does not exist | Display an error message without changing the list. |
| Add the same item twice and remove it once | One copy of the item remains in the cart. |
| Enter an invalid menu option | Display an error message and repeat the menu. |
| Choose to quit | End the program. |

## Before You Finish

Make sure that:
- Your program runs without errors.
- You use list methods to add and remove items.
- Your program checks whether an item exists before removing it.
- Your program does not add an empty string to the cart.
- Your program correctly displays all items.
- The menu repeats until the user chooses to quit.
- Every function includes a docstring.
- Your code includes useful comments explaining your logic.

Submit your completed starter Python file as directed by your instructor.

