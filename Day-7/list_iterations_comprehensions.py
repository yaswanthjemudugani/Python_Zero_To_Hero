# ==========================================================
# Example 1: List Concatenation
# ==========================================================

"""
The '+' operator creates a NEW list.

The '+=' operator modifies the EXISTING list.

Notice the difference in memory addresses.
"""

numbers = [3, 4]

print("========== List Concatenation ==========")

print("Original List :", numbers)
print("Memory ID     :", id(numbers))

print()

# Creates a new list
numbers = numbers + [5, 6]

print("Using '+'")
print(numbers)
print("Memory ID :", id(numbers))

print()

# Modifies the existing list
numbers += [7, 8]

print("Using '+='")
print(numbers)
print("Memory ID :", id(numbers))

print()


# ==========================================================
# Example 2: Iterating Through a List
# ==========================================================

"""
Use a for loop to access each element.
"""

ip_list = [
    "192.168.0.1",
    "192.168.0.2",
    "10.0.0.1",
    "10.0.0.2"
]

print("========== List Iteration ==========")

for ip in ip_list:
    print(ip)

print()


# ==========================================================
# Example 3: Membership Testing
# ==========================================================

"""
The 'in' operator checks whether an element exists in a list.
"""

target_ips = [
    "10.0.0.2",
    "10.0.0.5"
]

print("========== Membership Testing ==========")

for ip in target_ips:

    if ip in ip_list:
        print(f"✅ {ip} found in the list.")

    else:
        print(f"❌ {ip} not found.")

print()


# ==========================================================
# Example 4: List References
# ==========================================================

"""
Assigning one list to another does NOT create a copy.

Both variables point to the SAME list object.
"""

list_a = [1, 2, 3]

list_b = list_a

print("========== List References ==========")

print("list_a :", list_a)
print("list_b :", list_b)

list_b.append(4)

print()

print("After list_b.append(4)")

print("list_a :", list_a)
print("list_b :", list_b)

print()


# ==========================================================
# Example 5: Shallow Copy
# ==========================================================

"""
Use copy() when you need an independent list.
"""

list_c = list_a.copy()

list_c.append(6)

print("========== Shallow Copy ==========")

print("list_a :", list_a)
print("list_c :", list_c)

print()

print("Memory IDs")

print(id(list_a))
print(id(list_b))
print(id(list_c))

print()


# ==========================================================
# Example 6: List Comprehensions
# ==========================================================

"""
List comprehensions provide a concise way
to create new lists.
"""

numbers = [1, 2, 3, 4, 5, 6, 7]

greater_than_five = [
    number
    for number in numbers
    if number > 5
]

print("========== Numbers > 5 ==========")

print(greater_than_five)

print()


contributors = [
    "alice",
    "Bob",
    "CHARLIE"
]

formatted_names = [
    name.capitalize()
    for name in contributors
]

print("========== Capitalized Names ==========")

print(formatted_names)

print()


numbers = [
    1,
    7,
    8,
    14,
    21,
    30,
    50
]

divisible_by_seven = [
    number
    for number in numbers
    if number % 7 == 0
]

print("========== Divisible by 7 ==========")

print(divisible_by_seven)

print()


ai_team = [
    "Alice",
    "Bob",
    "Charlie"
]

data_team = [
    "Alice",
    "David",
    "Charlie"
]

common_members = [
    member
    for member in ai_team
    if member in data_team
]

print("========== Common Team Members ==========")

print(common_members)

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ '+' creates a new list.
✔ '+=' modifies the existing list.
✔ Use 'for' loops to iterate through lists.
✔ Use 'in' for membership testing.
✔ Assignment shares the same list reference.
✔ Use copy() to create an independent list.
✔ List comprehensions make code cleaner and more Pythonic.
"""

print("🎉 Day 07 - List Operations Practice Completed!")