"""
=============================================================
Day 03 - Arithmetic Operators in Python
=============================================================

Objective:
Learn how to perform mathematical calculations using Python's
built-in arithmetic operators.

Topics Covered:
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Floor Division (//)
6. Exponentiation (**)
7. Modulus (%)
8. Operator Precedence

Run this file and observe the output of each operation.
"""

# ==========================================================
# 1. Addition
# ==========================================================

print("Addition")
print(10 + 12)
print()

# ==========================================================
# 2. Subtraction
# ==========================================================

print("Subtraction")
print(12 - 10)
print()

# ==========================================================
# 3. Multiplication
# ==========================================================

print("Multiplication")
print(10 * 3)
print()

# ==========================================================
# 4. Division
# ==========================================================

# The '/' operator always returns a float.

print("Division")
print(9 / 2)
print()

# ==========================================================
# 5. Floor Division
# ==========================================================

# The '//' operator removes the decimal part
# by rounding down to the nearest whole number.

print("Floor Division")
print(9 // 2)
print()

# ==========================================================
# 6. Multiplication with Float
# ==========================================================

print("Multiplication with Float")
print(5 * 2.0)
print()

# ==========================================================
# 7. Exponentiation
# ==========================================================

# Calculates the power of a number.

print("Exponentiation")
print(10 ** 3)
print((2 ** 3) ** 3)
print()

# ==========================================================
# 8. Modulus
# ==========================================================

# Returns the remainder after division.

print("Modulus")
print(7 % 5)
print()

# ==========================================================
# 9. Operator Precedence
# ==========================================================

"""
Python evaluates mathematical expressions in this order:

1. Parentheses ()
2. Exponentiation **
3. Multiplication, Division, Floor Division, Modulus
4. Addition and Subtraction
"""

print("Operator Precedence")

result = (2 + 4) * 2 ** 3

print(result)
