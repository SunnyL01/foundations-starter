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
    
def challenge_one():
    """Run the first Escape Room challenge."""
    
    print("\nChallenge 1: Enter the Room")

    card = input("Do you have an access card? (y/n): ")
    code = input("Do you know the entry code? (y/n): ")
    alarm = input("Is the alarm active? (y/n): ")


    if can_enter(card, code, alarm):
        print("Door unlocked, you may enter.")
    else:
        print("Door locked, try again.")
        

# Challenge 2: Choose the Correct Door
def choose_door (keys):
    """Choose a door based on the number of keys."""
    # 0 keys: Neither door can be opened.
    # 1-2 keys: Open the wooden door.
    # 3 or more keys: Open the golden door.
    # There is a logic mistake in the conditions below.
    
    if keys >= 1:
        print("You may open the wooden door.")
    elif keys >= 3:
        print("You may open the golden door.")
    else:
        print("Neither door can be opened.")
        
def challenge_two():
    """Run the second Escape Room Challenge."""
    print("\nChallenge 2: Choose the Correct Door")
    keys = int(input("How many keys did you find?"))
    choose_door(keys)


# Challenge 3: Create the Final Lock
def can_escape(key, password, alarm):
    """Check whether the final door opens."""
    # The player must have the golden key.
    # The player must know the final password.
    # The alarm must NOT be active.
    
    # TODO: Wrote a conditional statement.
    # Return True if the door should open.
    # Otherwise, return False.
    
    pass

def challenge_three():
    """Run the final Escape Room challenge."""
    print("\nChallenge 3: Create the Final Lock")
    
    key = input("Do you have the golden key? (y/n): ")
    password = input("Do you know the final password? (y/n): ")
    alarm = input("Is the alarm active? (y/n): ")
    
    result = can_escape(key, password, alarm)
    
    if result == True:
        print("Congratulations! You escaped!")
    elif result == False:
        print("The final door is locked.")
    else:
        print("The final lock has not been completed.")
        
def main():
    """Allow students to select and test a challenge."""
    print("Welcome to the Escape Room.")
    
    while True:
        print("\n1. Enter the Room")
        print("2. Choose the Correct Door")
        print("3. Create the Final Lock")
        print("4. Quit")
        
        choice = input("Choose a challenge: ")
        
        if choice == "1":
            challenge_one()
        elif choice == "2":
            challenge_two()
        elif choice == "3":
            challenge_three()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid options.")
            
main()
        
