"""
=============================================================
Day 04 - Python String Operations
=============================================================

Objective:
Learn how Python strings can be accessed, combined,
repeated, and extracted using different operations.

Topics Covered:
1. String Indexing
2. Positive Indexing
3. Negative Indexing
4. String Immutability
5. String Concatenation
6. String Repetition
7. String Slicing

=============================================================
"""


# ==========================================================
# 1. STRING INDEXING
# ==========================================================

"""
Strings are ordered collections of characters.

Python uses zero-based indexing.

Example:

String:
G e n A I

Index:
0 1 2 3 4

"""


message = "GenAI is amazing!"


print("Original String:")
print(message)


print("\nCharacter at index 4:")
print(message[4])


print("\nCharacter at index 9:")
print(message[9])


print("\nString Length:")
print(len(message))


# Negative indexing starts from the end.

print("\nLast Character:")
print(message[-1])


print("\nCharacter using negative index:")
print(message[-8])


# ==========================================================
# 2. STRING IMMUTABILITY
# ==========================================================

"""
Strings are immutable.

This means:
- Existing string values cannot be modified directly.
- Any modification creates a new string.

The below code will generate an error:

message[0] = "X"

"""


# ==========================================================
# 3. STRING CONCATENATION
# ==========================================================

"""
Concatenation means joining multiple strings together.

The + operator is used.

"""


greeting = "Hello, "

role = "AI enthusiast"


full_greeting = greeting + role + "!"


print("\nConcatenated String:")
print(full_greeting)


# Converting non-string values using str()

version = 1.0


print("\nString Conversion:")
print("Version - " + str(version))


# ==========================================================
# 4. STRING REPETITION
# ==========================================================

"""
The * operator repeats strings multiple times.
"""


separator = "??"


print("\nRepeated String:")
print(separator * 10)


# ==========================================================
# 5. STRING SLICING
# ==========================================================

"""
Syntax:

string[start:stop:step]

start:
Starting index

stop:
Ending position (excluded)

step:
Number of characters to skip
"""


tech = "Machine Learning"


print("\nOriginal Text:")
print(tech)


# Extract characters from index 0 to 6

print("\nFirst Word:")
print(tech[0:7])


print("\nFirst Three Characters:")
print(tech[0:3])


print("\nLearning:")
print(tech[8:16])


# ==========================================================
# 6. DEFAULT SLICING VALUES
# ==========================================================

"""
If start or stop values are omitted,
Python automatically uses default limits.
"""


print("\nUsing Default Start:")
print(tech[:7])


print("\nUsing Default Start:")
print(tech[:3])


print("\nUsing Negative Index:")
print(tech[-3:])


# ==========================================================
# 7. STEP VALUE IN SLICING
# ==========================================================


print("\nEvery Second Character:")
print(tech[::2])


# Reverse String

print("\nReverse String:")
print(tech[::-1])
