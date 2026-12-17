Escape Room (Instructor Outline) 

Topic: Conditionals

Format: Pair work on comupters

Estimated Time: 6-8 minutes for Challenge 1

Learning Goals
1. Students will be able to identify and correct mmistaes in conditional statments.
2. Students will be able to test different input combinations to check whether their code works correctly.

Materials
- starter file: escape_room.py
- student instructions
- Thonny

Steps
1. (1 min) The instructor introduces the Escape Room and explains the rules for opening the first door. The player needs an access card or an entry code, and the alarm must not be acive in order to finish Challenge 1.
2. (2 min) Students work in pairs to run the provided code and test different combinations of inputs provided. They can compare the results with the door's rules and look for situations where the program behaves incorrectly.
3. (2-3 min) Students discuss about why the progam gives the incorrect result and correct the conditions. The instructor can ask students to explain how Python evalutes _and_ and _or_ when they appear in the same expression.
4. (1-2 min) Students run the corrected program with different inputs to confirm that the doors only opens when the requirements are met. The instructor can birefly discusses the mistake and the reason why testing different inputs is important.

Expected Solution

The original condition is:
- _card == "y" or code =="y" and alarm == "n"_

The corrected condition is
- _(card == "y" or code == "y") and alarm == "n"_

Explanaion: without the parentheses, the program may open the door when the player has an access card, even if the alarm is active.

The instructor should check whether students can:
1. Explain why the original conditin gives an incorrect result.
2. Correct the condition using parentheses.
3. Test different combinations of inputs, including cases where the alarm is active
* Student who only test one successful case may not notice the logic error.

Plans for the Remaining Challenges

Challenge 2: 
- Students will fix overlapping conditions in an if/elif/else statement so the program selects the correct door based on the number of keys

Challenge 3: 
- Students will write their own conditional statements to solve the final door challenge and test different combinations of inputs.

