# ==========================================================
# Example 1: Creating a List
# ==========================================================

"""
Lists are mutable collections, meaning their values can
be changed after creation.
"""

list1 = [1, 2.2, "abc"]

print("========== Original List ==========")
print(list1)

print()


# ==========================================================
# Example 2: append()
# ==========================================================

"""
append()

Purpose:
Adds a single element at the end of the list.

Important:
append() adds the complete object as one element.

Example:
Adding [4,5] creates a nested list.
"""

print("========== append() ==========")

list1.append([4, 5])

print(list1)

print()


# ==========================================================
# Example 3: extend()
# ==========================================================

"""
extend()

Purpose:
Adds multiple elements from another iterable.

Difference:

append():
[1,2].append([3,4])

Result:
[1,2,[3,4]]


extend():
[1,2].extend([3,4])

Result:
[1,2,3,4]
"""

print("========== extend() ==========")

list1.extend(["x", "y", "z"])

print(list1)

print()


# ==========================================================
# Example 4: insert()
# ==========================================================

"""
insert(index, value)

Purpose:
Adds an element at a specific position.

Syntax:

list.insert(position, value)
"""

print("========== insert() ==========")

list1.insert(3, False)

print(list1)

print()


# ==========================================================
# Example 5: Updating List Elements
# ==========================================================

"""
Lists are mutable.

Existing values can be replaced using index positions.
"""

print("========== Updating Elements ==========")

print("Before Update:")
print(list1)

# Updating element at index 4

list1[4] = [4, 5, 6, 7]

print()

print("After First Update:")
print(list1)


# Updating element again

list1[3] = True


print()

print("After Second Update:")
print(list1)

print()


# ==========================================================
# Example 6: clear()
# ==========================================================

"""
clear()

Purpose:
Removes all elements from the list.

The list object remains available,
but it becomes empty.
"""

print("========== clear() ==========")

temporary_list = [10, 20, 30, 40]

print("Before clear:")
print(temporary_list)


temporary_list.clear()


print()

print("After clear:")
print(temporary_list)

print("Length:", len(temporary_list))

print()


# ==========================================================
# Example 7: pop()
# ==========================================================

"""
pop()

Purpose:
Removes and returns an element.

Default behavior:
Removes the last element.

You can also provide an index.

Example:

list.pop(1)
"""

print("========== pop() ==========")


numbers = [10, 20, 30, 40]


print("Original List:")
print(numbers)


# Removes last element

removed_value = numbers.pop()


print()

print("After pop():")
print(numbers)

print()

print("Removed Element:")
print(removed_value)


# Removing element using index

numbers.pop(1)


print()

print("After pop(1):")
print(numbers)


print()


# ==========================================================
# Example 8: append vs extend Difference
# ==========================================================

"""
Understanding the difference between append() and extend()
is very important.

append():
Adds the complete object as one element.

extend():
Adds each item individually.
"""

print("========== append() vs extend() ==========")


append_example = [1, 2]

append_example.append([3, 4])


print("Using append:")
print(append_example)


extend_example = [1, 2]

extend_example.extend([3, 4])


print()

print("Using extend:")
print(extend_example)


