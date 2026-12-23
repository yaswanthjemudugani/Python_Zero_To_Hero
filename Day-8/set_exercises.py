"""
=============================================================
Day 08 - Python Sets
=============================================================

Objective:
Learn the fundamentals of Python Sets, including creating,
modifying, iterating, and performing common set operations.

Topics Covered:
1. Creating Sets
2. Unique Values
3. Empty Sets
4. Removing Duplicates
5. Adding Elements
6. Removing Elements
7. Updating Sets
8. Iterating Through a Set
9. Membership Testing
10. Frozen Sets

Expected Outcome:
- Understand how sets work.
- Learn why sets automatically remove duplicates.
- Practice adding and removing elements.
- Convert lists into sets.
- Understand immutable sets using frozenset().

=============================================================
"""

# ==========================================================
# Example 1: Creating a Set
# ==========================================================

"""
A Set is an unordered collection of unique values.

Features:
✔ Unordered
✔ Mutable
✔ Stores only unique elements
✔ Does not support indexing
"""

unique_ids = {1, 2, 3, 3, "a", "b", 4}

print("========== Creating a Set ==========")

print(unique_ids)
print("Length :", len(unique_ids))
print("Type   :", type(unique_ids))

print()


# ==========================================================
# Example 2: Empty Set
# ==========================================================

"""
An empty pair of curly braces {} creates a Dictionary,
NOT a Set.

To create an empty set, use set().
"""

print("========== Empty Set ==========")

empty_dict = {}
empty_set = set()

print("Using {}     :", type(empty_dict))
print("Using set()  :", type(empty_set))

print()


# ==========================================================
# Example 3: Removing Duplicate Values
# ==========================================================

"""
A common use of sets is removing duplicate values
from a list.
"""

sentences = [
    "Hello World",
    "AI is Amazing",
    "Hello World",
    "Python is Great",
    "AI is Amazing"
]

print("========== Removing Duplicates ==========")

print("Original List:")
print(sentences)

print()

unique_sentences = set(sentences)

print("Unique Values:")
print(unique_sentences)

print()

print("Convert Back to List:")
print(list(unique_sentences))

print()


# ==========================================================
# Example 4: Adding Elements
# ==========================================================

"""
add()

Adds a single element to the set.
"""

unique_ids = {1, 2, 3, "a", "b", 4}

print("========== add() ==========")

print("Before:")
print(unique_ids)

unique_ids.add(5)

print()

print("After:")
print(unique_ids)

print()


# ==========================================================
# Example 5: Removing Elements
# ==========================================================

"""
remove()

Removes a specific element from the set.

If the element does not exist,
Python raises a KeyError.
"""

print("========== remove() ==========")

unique_ids.remove(2)

print(unique_ids)

unique_ids.remove(3)

print(unique_ids)

print()


# ==========================================================
# Example 6: Updating a Set
# ==========================================================

"""
update()

Adds multiple elements from another iterable.
"""

print("========== update() ==========")

unique_ids.update(["AI", "ML", "LLM"])

print(unique_ids)

print()


# ==========================================================
# Example 7: Iterating Through a Set
# ==========================================================

"""
Sets are unordered.

The output order may differ every time
the program is executed.
"""

print("========== Iterating Through Set ==========")

for item in unique_ids:
    print(item)

print()


# ==========================================================
# Example 8: Membership Testing
# ==========================================================

"""
The 'in' operator checks whether
an element exists in the set.
"""

print("========== Membership Testing ==========")

if "AI" in unique_ids:
    print("✅ AI is present in the set.")

else:
    print("❌ AI is not present in the set.")

print()


# ==========================================================
# Example 9: Frozen Sets
# ==========================================================

"""
frozenset()

Creates an immutable version of a set.

Once created,
elements cannot be added, removed, or updated.
"""

print("========== Frozen Set ==========")

frozen_numbers = frozenset([1, 2, 3, 4, 4, 5])

print(frozen_numbers)
print(type(frozen_numbers))

print()

# Uncommenting the line below will raise an error.

# frozen_numbers.add(6)

print("Frozen sets are immutable.")

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Sets store only unique values.
✔ Sets are unordered.
✔ Sets are mutable.
✔ Sets do not support indexing.
✔ {} creates a dictionary.
✔ set() creates an empty set.
✔ add() inserts one element.
✔ update() inserts multiple elements.
✔ remove() deletes an element.
✔ frozenset() creates an immutable set.
"""

print("🎉 Day 08 - Set Practice Completed!")