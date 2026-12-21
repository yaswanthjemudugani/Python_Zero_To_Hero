# ==========================================================
# Example 1: Creating Lists
# ==========================================================

"""
A List is an ordered and mutable collection.

Features:
✔ Stores multiple values
✔ Can contain different data types
✔ Supports indexing
✔ Allows duplicate values
"""

sample_list = [
    "GPT-4",
    True,
    10,
    10.20,
    "Gemini"
]

# Empty lists can be created in two ways
empty_list_1 = []
empty_list_2 = list()

print("========== Creating Lists ==========")

print(sample_list)

print()


# ==========================================================
# Example 2: Built-in List Functions
# ==========================================================

"""
Useful built-in functions:

type()  -> Returns the data type
len()   -> Returns the number of elements
id()    -> Returns the memory address
"""

print("========== List Information ==========")

print("Data Type :", type(sample_list))
print("Length    :", len(sample_list))
print("Memory ID :", id(sample_list))

print()


# ==========================================================
# Example 3: Accessing List Elements (Indexing)
# ==========================================================

"""
Lists support both:

Positive Indexing
0 → n-1

Negative Indexing
-1 → Last element
"""

print("========== List Indexing ==========")

print("Element at Index 4 :", sample_list[4])
print("Element at Index 1 :", sample_list[1])

print()

print("Last Element       :", sample_list[-1])
print("Second Last        :", sample_list[-2])
print("Fourth From End    :", sample_list[-4])

print()

# Uncommenting the below line will raise an IndexError
# print(sample_list[5])


# ==========================================================
# Example 4: Updating List Elements
# ==========================================================

"""
Lists are mutable.

This means existing elements can be modified.
"""

print("========== Updating List ==========")

print("Before Update:")
print(sample_list)

sample_list[1] = False

print()

print("After Update:")
print(sample_list)

print()

# Notice that the memory address remains the same.
# This confirms that the list object itself is modified.

print("Memory ID :", id(sample_list))

print()


# ==========================================================
# Example 5: Adding Elements using append()
# ==========================================================

"""
append()

Adds a single element to the end of the list.
"""

print("========== append() ==========")

sample_list.append("NLP")

print(sample_list)

sample_list.append("LLM")

print(sample_list)

print()

print("Updated Length :", len(sample_list))

print()


# ==========================================================
# Example 6: Nested Lists (2D Lists)
# ==========================================================

"""
Lists can contain other lists.

These are called Nested Lists or Multi-dimensional Lists.

Access nested elements using multiple indexes.
"""

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, [9, 10, 11]]
]

print("========== Nested Lists ==========")

print(matrix)

print()

print("Element at matrix[1][2] :")
print(matrix[1][2])

print()

print("Element at matrix[2][2][1] :")
print(matrix[2][2][1])

print()

