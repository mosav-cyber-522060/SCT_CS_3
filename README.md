Password Strength Checker

A simple terminal-based Python tool that evaluates how strong a password is using common security best practices.
It checks password length and character variety, then gives you a strength rating along with suggestions for improvement.


Features:
Evaluates password strength instantly
Hidden input (password does not display while typing)
Clear strength label (Very Weak → Very Strong)
Helpful suggestions for improvement
Lightweight and beginner-friendly

How It Works:
The program calculates a score out of 7 points based on:

Length Score:
Password Length	Points
Less than 8	0
8–11	1
12–15	2
16 or more	3

Character Variety (1 point each)
Lowercase letters (a–z)
Uppercase letters (A–Z)
Numbers (0–9)
Special characters (! @ # $ % ^ & * etc.)

Strength Ratings:
Score	Rating
0–1	Very Weak
2–3	Weak
4–5	Moderate
6	Strong
7	Very Strong


Security Notes:
The password is not saved or stored.
Everything runs locally in memory.
Uses Python’s built-in getpass module for hidden input.

Possible Improvements:
Add entropy-based scoring
Detect common weak passwords
Compare against leaked password databases
Create a GUI version
Export results to a file


Tech Stack:
Python 3
Standard Library (getpass)

Author:
A simple educational CLI project built for learning and experimentation.
