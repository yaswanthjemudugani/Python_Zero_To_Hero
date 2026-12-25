"""
=============================================================
Day 11 - For Loop Exercises using range()
=============================================================

Objective:
Learn how to use Python's range() function to generate
number sequences and repeat tasks efficiently.

Topics Covered:
1. range() Function
2. start, stop, step
3. Converting range() to a List
4. Printing Even Numbers
5. Repeating Tasks
6. Ignoring Loop Variables
7. Real-World Examples

Expected Outcome:
- Understand how range() works.
- Generate custom number sequences.
- Repeat tasks efficiently.
- Write cleaner loops.

=============================================================
"""

# ==========================================================
# What is range()?
# ==========================================================

"""
range() generates a sequence of numbers.

Syntax:

range(stop)

range(start, stop)

range(start, stop, step)

Important:
The stop value is NOT included.
"""

print("========== range() Function ==========\n")


# ==========================================================
# Example 1: range(stop)
# ==========================================================

"""
Starts from 0 by default.

Print numbers from 0 to 4.
"""

print("========== Example 1 ==========")

for number in range(5):
    print(number)

print()


# ==========================================================
# Example 2: range(start, stop)
# ==========================================================

"""
Print participant numbers
from 90 to 100.
"""

print("========== Example 2 ==========")

for participant in range(90, 101):
    print(f"Participant ID : {participant}")

print()


# ==========================================================
# Example 3: Convert range() into a List
# ==========================================================

"""
A range object can be converted into
a list using list().
"""

print("========== Example 3 ==========")

numbers = list(range(1, 101))

print(type(numbers))
print(numbers)

print()


# ==========================================================
# Example 4: Even Numbers
# ==========================================================

"""
Generate even numbers using
the step parameter.
"""

print("========== Example 4 ==========")

even_numbers = list(range(2, 101, 2))

print(even_numbers)

print()


# ==========================================================
# Example 5: Multiples of 10
# ==========================================================

"""
Generate multiples of 10.
"""

print("========== Example 5 ==========")

multiples_of_ten = list(range(10, 101, 10))

print(multiples_of_ten)

print()


# ==========================================================
# Example 6: Reverse Counting
# ==========================================================

"""
Negative step values count backwards.
"""

print("========== Example 6 ==========")

for number in range(10, 0, -1):
    print(number)

print("🚀 Liftoff!")

print()


# ==========================================================
# Example 7: Ignoring Loop Variables
# ==========================================================

"""
Sometimes we only want to repeat
an action multiple times.

The loop variable is not required.

Use "_" as a convention.
"""

print("========== Example 7 ==========")

for _ in range(5):
    print("Analyzing Data...")

print()


# ==========================================================
# Example 8: Squares of Numbers
# ==========================================================

"""
Calculate squares from 1 to 10.
"""

print("========== Example 8 ==========")

for number in range(1, 11):
    print(f"{number}² = {number ** 2}")

print()


# ==========================================================
# Example 9: DevOps Example
# ==========================================================

"""
Imagine checking the status
of five servers.
"""

print("========== Example 9 ==========")

for server in range(1, 6):
    print(f"Checking Server-{server}... ✅ Healthy")

print()


# ==========================================================
# Example 10: AI Training Epochs
# ==========================================================

"""
Machine Learning models are trained
over multiple epochs.

This example simulates 10 epochs.
"""

print("========== Example 10 ==========")

for epoch in range(1, 11):
    print(f"Training Epoch {epoch}/10")

print("Model Training Completed!")

print()


# ==========================================================
# Example 11: Countdown Timer
# ==========================================================

"""
A simple countdown.
"""

print("========== Example 11 ==========")

for seconds in range(5, 0, -1):
    print(seconds)

print("⏰ Time's Up!")

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ range(stop) starts from 0.
✔ range(start, stop) begins from a custom value.
✔ range(start, stop, step) controls increments/decrements.
✔ The stop value is excluded.
✔ list(range()) converts a range into a list.
✔ Negative steps count backwards.
✔ "_" is used when the loop variable is not needed.
✔ range() is widely used in loops, automation, testing,
  data processing, AI training, and DevOps scripts.
"""

print("🎉 Day 11 - range() Practice Completed!")