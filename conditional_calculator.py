"""
Filename: conditional_calculator.py
Author: <Cintra-DeVantier, Leo>
Created: <09/09/2025>
Instructor: Holtslander
"""

import time

print("Hello user. This is a Conditional Calculator where you will input the first numeric, operator, and second numeric separately.")
time.sleep(2)
numeric1 = float(input("Enter the first numeric (no alphabetical letters):\n"))
operator = input("Enter the operator (input the symbol):\n")
numeric2 = float(input("Enter the second numeric (no alphabetical letters):\n"))
print("Processing...")
time.sleep(3)

if operator == "+":
    print(f"Your answer is {numeric1 + numeric2}")
elif operator == "-":
    print(f"Your answer is {numeric1 - numeric2}")
elif operator == "*" or operator == "x":
    print(f"Your answer is {numeric1 * numeric2}")
elif operator == "/":
    print(f"Your answer is {numeric1 / numeric2}")
elif operator == "^":
    print(f"Your answer is {numeric1 ** numeric2}")