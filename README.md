# Give-code-face-
Grade Checker App
Student Information:
 Name: Ruth Praise Victory
 Cohort:
 Brief chosen: Grade checker

How to run mani.py
Open main.py in a Python environment like Google Collab. 
Run the program.
Enter the three subject names.
Enter the marks for each subject.
If a mark is outside the range 0-100, the program will display an error message and ask for the mark again.
The program displays the grade for each subject, the average mark and the overall verdict.

Live App Link:
https://pocket-python-behavior.lovable.app/

Testing:
Test   Input       Python Output                     App Output
1     90,75,80   A,A,A,Average= 81.667, PASS      A,A,A,Average= 81.667, PASS
2     80,80,80   A,A,A,Average= 80.0, PASS        A,A,A,Average= 80, PASS
3     55,55,55   D,D,D,Average= 55.0, PASS        D,D,D,Average= 55, PASS 
4     54,54,54   E,E,E,Average= 54.0, FAIL        E,E,E,Average= 54, FAIL
5     -90,75,80  Invalid Input. Marks must        Invalid Input
                 be between 0 and 100

While the Pyhton program displays the range after an invalid input, the web app displays Marks 0-100 in the input field before the user enters data. Both versions implement the same validation rule.

Reflection Questions:
1. Which parts of your python code can you still recognise in the app, and which changed?
 I can still recognise the input validation, grade boundaries, grade calculations, average calculation and overall verdict from my Python program. The main difference is that the web app collects all the inputs on one page and displays the grades, average and verdict together in the summary section, while the Python program displays them at different stages as the program progresses.

2.   Did the app ever give a different answer from your Python? What caused it, and how did 
you find out? 
 No significant changes were found. The only difference was in the formatting. The Python program displayed the averages with decimal places such as 80.0, while the web app displayed the same values without unnecessary decimal places such as 80. However, the overall verdict remained the same.

3. What did the AI add that you didn't ask for? Was any of it wrong or unnecessary?
 There were no extra features added by AI that I did not ask for. All the changes to the web app were based on my prompt, including designing the app better and creating the summary section and functionality for the Grade Checker button. There were no unnecessary changes as all of them improved the web app without altering the program logic.

4. Who could actually use this app, and what would you need to change before giving it to 
them? 
 This web app can be used by used by students and teachers to check their grades and performance. However, before releasing it I would improve how the invalid inputs are handled and add features like downloading the results.
