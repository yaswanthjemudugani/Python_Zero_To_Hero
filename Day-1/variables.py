"""
=============================================================
Day 1 - Variables, Comments & Naming Conventions (PEP 8)
=============================================================

Objective:
Learn how to create variables, assign values, write comments,
and follow Python naming conventions (PEP 8).

Topics Covered:
1. Variables
2. Data Types
3. Variable Reassignment
4. Multiple Variable Assignment
5. Comments
6. Importing Modules
7. Variable Naming (PEP 8)

Expected Outcome:
- Understand variables and data types.
- Modify variable values.
- Assign multiple variables.
- Write meaningful comments.
- Follow Python naming conventions.

=============================================================
"""

# ==========================================================
# Importing Modules
# ==========================================================

"""
Python provides many built-in modules.

The math module contains useful mathematical functions
and constants like pi (π).
"""

import math


# ==========================================================
# Example 1 : Creating Variables
# ==========================================================

"""
A variable stores data in memory.

Syntax:

variable_name = value
"""

print("========== Example 1 ==========")

company_name = "Rise n Shine"      # String
student_age = 13                   # Integer

print("Hello World")
print("Company Name :", company_name)
print("Student Age :", student_age)

print()


# ==========================================================
# Example 2 : Modifying Variables
# ==========================================================

"""
Variables can be updated at any time.
The latest assigned value replaces the previous one.
"""

print("========== Example 2 ==========")

print("Before Modification :", company_name)

company_name = "Rns Tech"

print("After Modification  :", company_name)

print()


# ==========================================================
# Example 3 : Multiple Variable Assignment
# ==========================================================

"""
Python allows assigning multiple variables
in a single line.
"""

print("========== Example 3 ==========")

temperature, user_age, grade = 30, 20, "A"

print("Temperature :", temperature)
print("User Age    :", user_age)
print("Grade       :", grade)

print()


# ==========================================================
# Example 4 : Assigning New Values
# ==========================================================

"""
Multiple variables can also be reassigned.
"""

print("========== Example 4 ==========")

age, name = 28, "Alice"

print("Age  :", age)
print("Name :", name)

print()


# ==========================================================
# Example 5 : Using the math Module
# ==========================================================

"""
Calculate the circumference of a circle.

Formula:
Circumference = 2 × π × radius
"""

print("========== Example 5 ==========")

radius = 5

circumference = 2 * radius * math.pi

print(f"Radius        : {radius}")
print(f"Circumference : {circumference:.2f}")

print()


# ==========================================================
# Example 6 : Writing Good Comments
# ==========================================================

"""
Comments improve code readability.

Good comments explain WHY the code exists,
not simply WHAT the code does.
"""

# Activate the user's account after email verification.
is_active = True

print("========== Example 6 ==========")
print("User Active :", is_active)

print()


# ==========================================================
# Example 7 : Variable Naming (PEP 8)
# ==========================================================

"""
PEP 8 is Python's official style guide.

Use descriptive variable names
written in snake_case.
"""

print("========== Example 7 ==========")

total_count = 100          # Good
_hidden_value = 42         # Internal-use convention

print(total_count)
print(_hidden_value)

print()


# ==========================================================
# Example 8 : Case Sensitivity
# ==========================================================

"""
Python is case-sensitive.

These are two different variables.
"""

print("========== Example 8 ==========")

Max_value = 100
max_value = 200

print("Max_value =", Max_value)
print("max_value =", max_value)

print()


# ==========================================================
# Example 9 : Descriptive Variable Names
# ==========================================================

"""
Choose meaningful variable names
that clearly describe their purpose.
"""

print("========== Example 9 ==========")

max_person_weight = 99

print("Maximum Allowed Weight :", max_person_weight)

print()


# ==========================================================
# Example 10 : Constants
# ==========================================================

"""
Constants are written using ALL_CAPS.

Python doesn't enforce constants,
but ALL_CAPS is the standard convention.
"""

print("========== Example 10 ==========")

PI = 3.1416
DAYS_IN_YEAR = 365
MAX_CONNECTIONS = 10

print("PI              :", PI)
print("Days in Year    :", DAYS_IN_YEAR)
print("Max Connections :", MAX_CONNECTIONS)

print()


# ==========================================================
# Example 11 : Avoid Shadowing Built-in Functions
# ==========================================================

"""
Avoid using names like:

list
dict
str
int
set

These are built-in Python functions.

Bad Example:
list = [1, 2, 3]

Good Example:
student_list = [1, 2, 3]
"""

print("========== Example 11 ==========")

student_list = [1, 2, 3]

print(student_list)

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Variables store data.
✔ Variables can be modified.
✔ Python supports multiple assignment.
✔ Import modules using the import keyword.
✔ Use meaningful variable names.
✔ Follow PEP 8 naming conventions.
✔ Write comments that explain WHY.
✔ Use ALL_CAPS for constants.
✔ Avoid using Python built-in names as variables.
✔ Python is case-sensitive.
"""

print("🎉 Day 1 - Variables Practice Completed!")