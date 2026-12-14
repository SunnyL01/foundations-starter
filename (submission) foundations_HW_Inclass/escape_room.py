# CSC110 Final Project
# In-Class Activity: Python Escape Room
# Main Topic: Conditionals

# Challenge 1: Enter the Room
def can_enter (card, code, alarm):
    """Check whether the entrance door opens."""
    # The player needs an access card OR an entry code to open the door.
    # The alarm must NOT be active. 
    # There is a logic mistake in this condition.
    if card == "y" or code == "y" and alarm == "n": 
        return True
    else:
        return False
    
def main():
    """Run the first Escape Room challenge."""
    
    print("Welcome to the Python Escape Room.")

    card = input("Do you have an access card? (y/n): ")
    code = input("Do you know the entry code? (y/n): ")
    alarm = input("Is the alarm active? (y/n): ")


    if can_enter(card, code, alarm):
        print("Door unlocked, you may enter.")
    else:
        print("Door locked, try again.")
        
main()
