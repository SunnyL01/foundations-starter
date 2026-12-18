# Escape Room (Instructor Outline)

Topic: Conditionals

Format: Pair work on computers

Estimated Time: 25 minutes

## Learning Goals

1. Identify and correct errors involving Boolean operators and the order of conditional statements.
2. Write conditional statements based on given requirements.
3. Test different input combinations and boundary cases to check whether their code works correctly.

## Materials

- Starter file: `IC escape_room.py`
- Student instructions: `IC escape_room (student instructions).md`
- Thonny

## Common Misconceptions

1. Students may not realize that multiple conditions can be true at the same time and that the order or grouping of conditions can affect the program's result.
2. Students may assume their conditional logic works correctly after testing only a few inputs, without considering boundary cases or other possible combinations.

## Setup

- Make the starter file and student instructions available to each pair.
- Keep the instructor outline separate from the student materials.
- Check that the program runs in Thonny before class.
- Ask students to save their own copy of the Python file and use the testing tables to record their results.

## Activity Steps

### Introduction (2 min)

- Introduce the Escape Room and explain that students will work in pairs to complete three connected challenges. Ask students to take turns writing code and checking the results. Explain that they should complete the challenges in order, even though the menu allows them to select any challenge for testing.

### Challenge 1: Enter the Room (6 min)

- Explain the requirements for opening the entrance. Students should understand that the player needs an access card or an entry code, and the alarm must be inactive.
- Have students run the original code and compare the actual results with the expected results in the student instructions.
- Ask students to identify which inputs cause the door to open incorrectly. Encourage them to explain why this happens before changing the code.

Expected Solution

The original condition is:

```python
card == "y" or code == "y" and alarm == "n"
```

The corrected condition is:

```python
(card == "y" or code == "y") and alarm == "n"
```

Explanation: Python evaluates `and` before `or`. Without the parentheses, the program may open the door when the player has an access card, even if the alarm is active.

The original code gives incorrect results for these two combinations:

- Card: y, Code: n, Alarm: y
- Card: y, Code: y, Alarm: y

Students should test all eight combinations again after fixing the code.

### Challenge 2: Choose the Correct Door (7 min)

- Introduce the rules for choosing between the wooden door and the golden door.
- Ask students to test the original program using different numbers of keys, especially the boundary values of 2 and 3.
- The original code checks whether the player has at least one key before checking whether the player has at least three keys.

One correct solution is:

```python
if keys >= 3:
    print("You may open the golden door.")
elif keys >= 1:
    print("You may open the wooden door.")
else:
    print("Neither door can be opened.")
```

- Students may also solve the problem by rewriting the conditions so they do not overlap.
- The instructor should check whether students understand that both original conditions can be true, but Python only executes the first matching branch in an `if/elif/else` statement.
- Students should test 0, 1, 2, 3, and 4 keys before moving on.

### Challenge 3: Create the Final Lock (7 min)

- Ask students to read the requirements for opening the final exit and complete the `can_escape()` function.
- Unlike the previous challenges, students need to write their own condition rather than fix an existing one.

One correct solution is:

```python
if key == "y" and password == "y" and alarm == "n":
    return True
else:
    return False
```

The only combination that should allow the player to escape is:

- Golden Key: y
- Password: y
- Alarm Active: n

- All seven other combinations should keep the door locked.
- The instructor should encourage students to test cases where only one requirement is missing, rather than testing only the successful combination.

### Wrap-Up Discussion (3 min)

- Ask students to share one mistake they found and explain how they corrected it.
- Discuss why grouping conditions, ordering conditions, and testing different inputs are important when writing conditional statements.

## Evidence of Learning

The instructor should look for the following:

- Boolean operators: Students can explain why parentheses are needed in Challenge 1.
- Condition order: Students can explain why the original program chooses the wooden door when the player has three keys.
- Writing conditionals: Students can write a correct condition for the final door.
- Testing: Students check successful cases, unsuccessful cases, and boundary values.

Ask students to show their corrected code and completed testing tables.

- If students fix the code but cannot explain why the original code was incorrect, the instructor should ask them to walk through the conditions using a specific input.
- If students only test successful cases, the instructor should ask them to test situations where one requirement is missing.
- Students do not need to use the exact same solution as the instructor, as long as their conditional statements produce the correct results.
