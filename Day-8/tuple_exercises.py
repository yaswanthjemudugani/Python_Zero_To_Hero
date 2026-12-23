"""
=============================================================
Day 08 - Python Tuples
=============================================================

Objective:
Learn the fundamentals of Python Tuples, including creating,
accessing, unpacking, slicing, iterating, and converting
between lists and tuples.

Topics Covered:
1. Creating Tuples
2. Tuple Indexing
3. Tuple Immutability
4. Single-Element Tuples
5. Type Casting
6. Tuple Unpacking
7. Nested Tuples
8. Iterating Through Tuples
9. Membership Testing
10. Tuple Slicing
11. Creating Tuples using Comprehensions

Expected Outcome:
- Understand how tuples work.
- Learn when to use tuples instead of lists.
- Practice tuple indexing and slicing.
- Work with nested tuples.
- Convert between lists and tuples.

=============================================================
"""

# ==========================================================
# Example 1: Creating Tuples
# ==========================================================

"""
A Tuple is an ordered and immutable collection.

Features:
✔ Ordered
✔ Immutable
✔ Allows duplicate values
✔ Supports indexing and slicing
"""

location = (37.7749, -122.4194)

# Empty tuples can be created in two ways
empty_tuple_1 = ()
empty_tuple_2 = tuple()

print("========== Creating Tuples ==========")

print("Location:", location)
print("Empty Tuple 1:", empty_tuple_1)
print("Empty Tuple 2:", empty_tuple_2)

print()


# ==========================================================
# Example 2: Accessing Tuple Elements
# ==========================================================

"""
Tuple elements are accessed using indexes.

Positive Indexing:
0 → n-1

Negative Indexing:
-1 → Last element
"""

print("========== Tuple Indexing ==========")

print("Latitude :", location[0])
print("Longitude:", location[1])

print()


# ==========================================================
# Example 3: Tuple Immutability
# ==========================================================

"""
Tuples are immutable.

Once created, their values cannot be modified.
"""

print("========== Tuple Immutability ==========")

# Uncommenting the line below will raise an error.

# location[1] = -100

print("Tuples cannot be modified after creation.")

print()


# ==========================================================
# Example 4: Single-Element Tuple
# ==========================================================

"""
A comma is required to create a single-element tuple.
"""

number = (10,)

print("========== Single Element Tuple ==========")

print(number)
print(type(number))

print()


# ==========================================================
# Example 5: Type Casting
# ==========================================================

"""
Convert between List and Tuple using:

tuple()
list()
"""

numbers_list = [1, 2, 3, 4, 5]

print("========== Type Casting ==========")

print("Original List :", numbers_list)
print(type(numbers_list))

numbers_tuple = tuple(numbers_list)

print()

print("Converted Tuple :", numbers_tuple)
print(type(numbers_tuple))

converted_back = list(numbers_tuple)

print()

print("Converted Back to List :", converted_back)
print(type(converted_back))

print()


# ==========================================================
# Example 6: Creating Tuple from a String
# ==========================================================

"""
Each character becomes a separate tuple element.
"""

letters = tuple("hello")

print("========== Tuple from String ==========")

print(letters)
print("Length:", len(letters))

print()


# ==========================================================
# Example 7: Tuple Unpacking
# ==========================================================

"""
Tuple unpacking assigns tuple values to multiple variables.
"""

latitude, longitude = location

print("========== Tuple Unpacking ==========")

print("Latitude :", latitude)
print("Longitude:", longitude)

print()


# ==========================================================
# Example 8: Nested Tuples
# ==========================================================

"""
Tuples can contain other tuples.

Use multiple indexes to access nested values.
"""

matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

print("========== Nested Tuples ==========")

print("Element at matrix[1][1]:", matrix[1][1])
print("Element at matrix[2][1]:", matrix[2][1])

print()


# ==========================================================
# Example 9: Iterating Through a Tuple
# ==========================================================

numbers = (1, 2, 3, 4, 5)

print("========== Iterating Through Tuple ==========")

for number in numbers:
    print(number)

print()


# ==========================================================
# Example 10: Membership Testing
# ==========================================================

"""
The 'in' operator checks whether an element exists.
"""

search_number = 2

print("========== Membership Testing ==========")

if search_number in numbers:
    print(f"✅ {search_number} found in the tuple.")
else:
    print(f"❌ {search_number} not found.")

print()


# ==========================================================
# Example 11: Tuple Slicing
# ==========================================================

"""
Syntax:

tuple[start:stop:step]
"""

tuple_data = (1, 2, 3, 4, 5)

print("========== Tuple Slicing ==========")

print("First Three Elements :", tuple_data[0:3])
print("Middle Elements      :", tuple_data[1:4])
print("Reversed Tuple       :", tuple_data[::-1])

print()


# ==========================================================
# Example 12: Tuple Comprehension (Using Generator + tuple())
# ==========================================================

"""
Tuples do not support comprehension directly.

Instead, create a generator expression and
convert it into a tuple.
"""

numbers = (1, 2, 3, 4, 5)

even_numbers = tuple (
    number
    for number in numbers
    if number % 2 == 0
)

print("========== Even Numbers ==========")

print(even_numbers)

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Tuples are ordered.
✔ Tuples are immutable.
✔ Tuples support indexing and slicing.
✔ Tuples allow duplicate values.
✔ Use tuple() and list() for type conversion.
✔ Tuple unpacking assigns values to variables.
✔ Nested tuples use multiple indexes.
✔ Membership testing uses 'in'.
✔ Reverse a tuple using [::-1].
"""

print("🎉 Day 08 - Tuple Practice Completed!")