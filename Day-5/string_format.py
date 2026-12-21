"""
=============================================================
Day 05 - String Formatting in Python
=============================================================

Objective:
Learn different ways to format strings in Python using
string concatenation and f-strings.

Topics Covered:
1. String Concatenation
2. F-Strings
3. Formatting Numbers with F-Strings

Prerequisite:
Basic understanding of Python variables and strings.

Expected Outcome:
- Combine strings using different techniques.
- Understand why f-strings are preferred.
- Format floating-point numbers with precision.
=============================================================
"""

# ==========================================================
# Example 1: String Concatenation
# ==========================================================

"""
String concatenation means joining multiple strings together.

The '+' operator is used to combine strings.

Note:
If you want to concatenate a number (int/float),
you must first convert it into a string using str().
"""

model_name = "GPT"
version = 4
message = "Hello"

print("========== String Concatenation ==========")

print(message + " from " + model_name + " - " + str(version) + "!")

print()


# ==========================================================
# Example 2: Using F-Strings (Recommended)
# ==========================================================

"""
F-Strings (Formatted String Literals) provide a cleaner,
more readable, and efficient way to format strings.

Advantages:
✔ Easier to read
✔ Automatically converts variables to strings
✔ Faster than traditional concatenation
✔ Allows expressions inside {}

Syntax:

f"Text {variable}"
"""

print("========== F-Strings ==========")

print(f"{message} from {model_name} - {version}!")

print()


# ==========================================================
# Example 3: Formatting Numbers
# ==========================================================

"""
F-Strings can also format numeric values.

Common format specifiers:

:.2f   -> Display 2 decimal places
:.3f   -> Display 3 decimal places
:.4f   -> Display 4 decimal places

Useful for:
- Prices
- Percentages
- Financial calculations
- Scientific values
"""

tokens_used = 123
cost_per_token = 0.001

# Calculate the total token cost
total_cost = tokens_used * cost_per_token

print("========== Number Formatting ==========")

print(f"Tokens Used      : {tokens_used}")
print(f"Cost Per Token   : ${cost_per_token}")
print(f"Total Cost       : ${total_cost:.2f}")

print()


# ==========================================================
# Quick Comparison
# ==========================================================

"""
Traditional Concatenation:

"Hello " + name + str(age)

F-String:

f"Hello {name} {age}"

👉 F-Strings are cleaner, easier to read, and are the
recommended approach in modern Python.
"""

print("========== Comparison ==========")

name = "Yaswanth"
course = "Python Zero To Hero"

# Traditional Concatenation
print("Using Concatenation:")
print("Welcome " + name + " to " + course)

print()

# Using F-Strings
print("Using F-Strings:")
print(f"Welcome {name} to {course}")

print()

print("🎉 Day 05 - String Formatting Practice Completed!")
