# In-Class Activity — Python Escape Room

**Topic:** Conditionals  
**Format:** Work in pairs on a computer.  
**Estimated Time:** 20–25 minutes

## Introduction
- Welcome to the Python Escape Room! In this activity, you and your partner will solve three connected Python challenges to unlock doors and escape from a virtual room.
- Open `IC escape_room.py` in Thonny. You can use the menu to select and test each challenge. Complete the challenges in order and check your solutions before moving to the next one.
- Use lowercase y or n when answering yes-or-no questions. For Challenge 2, enter a non-negative integer.
- Take turns writing code and checking the results with your partner.
- After editing your code, save it and click Run again in Thonny before testing the new version.

## Challenge 1: Enter the Room

You are standing in front of a locked entrance.

To open the door, you must meet both requirements:
- You have an access card OR know the entry code.
- The alarm must NOT be active.

There is a logic error in the Python code. Sometimes, the door opens when it should stay locked.

Your task is to find the mistake and fix it.

### Instructions
1. Select Challenge 1 and run the program with different inputs.
2. Find the cases where the actual result does not match the expected result.
3. Discuss with your partner why the program behaves incorrectly.
4. Correct the conditional statement in the can_enter() function.
5. Test all eight combinations again after making your changes.

### Test Your Program

Record the actual result before and after fixing the code.

| Access Card | Entry Code | Alarm Active | Expected Result | Before Fix | After Fix |
| --- | --- | --- | --- | --- | --- |
| n | n | n | Locked |  |  |
| n | y | n | Unlocked |  |  |
| y | n | n | Unlocked |  |  |
| y | y | n | Unlocked |  |  |
| n | n | y | Locked |  |  |
| n | y | y | Locked |  |  |
| y | n | y | Locked |  |  |
| y | y | y | Locked |  |  |

### Discussion Questions
1. Which input combinations gave incorrect results?
2. Why did the original conditional statement behave incorrectly?
3. Why was testing only one or two combinations not enough?

## Challenge 2: Choose the Correct Door

After entering the room, you find some keys and two possible doors: a wooden door and a golden door. The golden door leads to the final exit.

The program should choose a door based on the number of keys you have.

The rules are:
- If you have no keys, neither door can be opened.
- If you have one or two keys, you may open the wooden door.
- If you have three or more keys, you may open the golden door.

However, the program sometimes chooses the wrong door.

### Instructions
1. Select Challenge 2.
2. Test the program using different numbers of keys.
3. Identify the inputs that cause incorrect results.
4. Examine the conditions in the choose_door() function.
5. Change the order of the conditions or rewrite them to fix the problem.
6. Test your solution again before moving to Challenge 3.

### Test Your Program

Record the actual result before and after fixing the code.

| Number of Keys | Expected Result | Before Fix | After Fix |
| --- | --- | --- | --- |
| 0 | Neither door |  |  |
| 1 | Wooden door |  |  |
| 2 | Wooden door |  |  |
| 3 | Golden door |  |  |
| 4 | Golden door |  |  |

### Discussion Questions
1. Which numbers of keys caused the original program to choose the wrong door?
2. Can more than one condition be true at the same time?
3. Why does the order of the conditions matter in an if/elif/else statement?

## Challenge 3: Create the Final Lock

After passing through the golden door, you reach the final exit.

The exit will only open when all three requirements are met:
- You have the golden key.
- You know the final password.
- The alarm is not active.

Unlike the previous challenges, the conditional statement has not been written yet. You and your partner need to create it yourselves.

### Instructions
1. Read the requirements for opening the final door.
2. Complete the can_escape() function.
3. Your function should return True when all the requirements are met. Otherwise, it should return False.
4. Select Challenge 3 and test your code.
5. Make sure your program works for all possible input combinations.

### Test Your Program

Complete the expected result column before running your program. Record the actual result after running your code.

| Golden Key | Password | Alarm Active | Expected Result | Actual Result |
| --- | --- | --- | --- | --- |
| n | n | n |  |  |
| n | y | n |  |  |
| y | n | n |  |  |
| y | y | n |  |  |
| n | n | y |  |  |
| n | y | y |  |  |
| y | n | y |  |  |
| y | y | y |  |  |

### Discussion Questions
1. Which combination should allow the player to escape?
2. What happens when only one requirement is missing?
3. How did you make sure your conditional statement works correctly?

## Before You Finish

Make sure that you have completed all three challenges, tested your solutions, and discussed your results with your partner.

Show your corrected code and completed test tables to the instructor. Explain why the original code was wrong in Challenges 1 and 2, and how you tested Challenge 3.


