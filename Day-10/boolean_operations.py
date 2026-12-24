"""
=============================================================
Day 10 - Boolean Operations
=============================================================

Objective:
Learn about Boolean values (True and False), how Python
treats Booleans internally, and how they are used in
conditional statements.

Topics Covered:
1. Boolean Values
2. Boolean Arithmetic
3. Conditional Statements
4. Truthy and Falsy Values

Expected Outcome:
- Understand True and False.
- Learn how Booleans behave as integers.
- Use Booleans in decision making.
- Understand Truthy and Falsy values.

=============================================================
"""

# ==========================================================
# What is a Boolean?
# ==========================================================

"""
A Boolean is a data type that has only two possible values:

✔ True
✔ False

Internally in Python:

True  = 1
False = 0

This allows Booleans to participate
in mathematical operations.
"""

print("========== Boolean Basics ==========\n")


# ==========================================================
# Example 1: Boolean Arithmetic
# ==========================================================

"""
Since:

True = 1
False = 0

Python can perform arithmetic operations
using Boolean values.
"""

print("========== Boolean Arithmetic ==========")

cardio_completed = True
strength_completed = False

bonus_points = cardio_completed + strength_completed

print("Cardio Completed :", cardio_completed)
print("Strength Completed:", strength_completed)

print()

print("Bonus Points Earned:", bonus_points)

print()


# ==========================================================
# Example 2: Using Boolean Values in Conditions
# ==========================================================

"""
Booleans are commonly used with if statements.
"""

print("========== if Statement ==========")

if bonus_points > 0:
    print(
        f"🎉 Great job! You earned {bonus_points} bonus point(s)."
    )

else:
    print(
        "No bonus points today."
    )

print()


# ==========================================================
# Example 3: Truthy and Falsy Values
# ==========================================================

"""
Python automatically treats certain values
as True or False.

Falsy Values:

False
0
0.0
None
''
[]
{}
set()

Everything else is considered Truthy.
"""

print("========== Truthy & Falsy ==========")

username = "Rns"

if username:
    print(f"Welcome back, {username}!")

else:
    print("Please enter your username.")

print()


# ==========================================================
# Example 4: Empty String (Falsy)
# ==========================================================

"""
An empty string evaluates to False.
"""

print("========== Empty String ==========")

username = ""

if username:
    print(f"Welcome back, {username}")

else:
    print("❌ Username cannot be empty.")

print()


# ==========================================================
# Example 5: Boolean Comparison
# ==========================================================

"""
Comparison operators return Boolean values.
"""

print("========== Boolean Comparisons ==========")

age = 20

print(age >= 18)
print(age == 20)
print(age < 18)

print()


# ==========================================================
# Example 6: Boolean Values in Real-World Scenarios
# ==========================================================

"""
Example:

Checking whether a user is allowed
to access a premium feature.
"""

print("========== Real-World Example ==========")

is_logged_in = True
has_premium_subscription = False

print("User Logged In :", is_logged_in)
print("Premium Member :", has_premium_subscription)

if is_logged_in:
    print("User can access the dashboard.")

else:
    print("Please log in.")

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Boolean values are True and False.
✔ True behaves like 1.
✔ False behaves like 0.
✔ Booleans are widely used in if statements.
✔ Empty strings evaluate to False.
✔ Non-empty strings evaluate to True.
✔ Comparison operators always return Boolean values.
"""

print("🎉 Day 10 - Boolean Operations Practice Completed!")