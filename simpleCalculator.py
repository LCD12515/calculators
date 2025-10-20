"""
Filename: simple_calculator.py
Author: <Cintra-DeVantier, Leo>
Created: <08/28/2025>
Instructor: Holtslander
"""

number1 = float(input("Enter first number:\n"))
operator = input("Enter operator:\n")
number2 = float(input("Enter second number:\n"))

if operator == "+":
    print(number1 + number2)
if operator == "-":
    print(number1 - number2)
if operator == "*" or operator == "x":
    print(number1 * number2)
if operator == "/":
    print(number1 / number2)
if operator == "^":
    print(number1 ** number2)
