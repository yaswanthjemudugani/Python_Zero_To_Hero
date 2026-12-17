"""
=============================================================
Day 03 - User Input & Type Casting
=============================================================

Objective:
Learn how to interact with users by accepting keyboard input.

Topics Covered:
1. input()
2. String Concatenation
3. Type Casting
4. Performing Calculations

Note:
The input() function always returns data as a string.
Convert it to int() or float() before performing calculations.
"""

# ==========================================================
# Example 1 - Reading User Input
# ==========================================================

name = input("Enter your name: ")

age = input("Enter your age: ")

print()

print(name + " is " + age + " years old.")

print()

print("Type of age:", type(age))

print()

# ==========================================================
# Example 2 - Type Casting
# ==========================================================

training_hours = input("Enter hours spent training the model: ")

iterations = input("Enter the number of model iterations: ")

datasets = input("Enter the number of datasets: ")

# Convert string values into integers.

total = int(iterations) * int(datasets)

print()

print("Training Hours :", training_hours)

print("Total Iterations Processed :", total)
