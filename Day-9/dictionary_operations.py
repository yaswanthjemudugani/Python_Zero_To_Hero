"""
=============================================================
Day 09 - Python Dictionary Operations
=============================================================

Objective:
Learn the most commonly used dictionary methods such as
copying, updating, iterating, merging, and removing data.

Topics Covered:
1. Dictionary Assignment
2. Shallow Copy using copy()
3. Clearing Dictionaries
4. Merging Dictionaries
5. keys(), values(), items()
6. Iterating through Dictionaries
7. Dictionary Membership
8. Dictionary Union & Intersection
9. Removing Dictionary Items

Expected Outcome:
- Understand dictionary references.
- Learn the difference between assignment and copy().
- Iterate through dictionaries efficiently.
- Merge dictionaries.
- Remove dictionary items safely.

=============================================================
"""

# ==========================================================
# Example 1: Dictionary Assignment
# ==========================================================

"""
Assigning one dictionary to another DOES NOT create a new copy.

Both variables point to the same dictionary in memory.
"""

print("========== Dictionary Assignment ==========")

model_params = {
    "layers": 24,
    "units": 512,
    "activation": "relu"
}

shared_params = model_params

print("Original Dictionary:")
print(model_params)

print()

print("Shared Dictionary:")
print(shared_params)

print("\nMemory IDs")
print(id(model_params))
print(id(shared_params))

print()

# Modify original dictionary
model_params["units"] = 1024

print("After updating model_params:")

print(model_params)
print(shared_params)

print()

# Modify shared dictionary
shared_params["layers"] = 48

print("After updating shared_params:")

print(model_params)
print(shared_params)

print()


# ==========================================================
# Example 2: Creating an Independent Copy
# ==========================================================

"""
Use copy() to create a separate dictionary.

Changes made to one dictionary will not affect the other.
"""

print("========== copy() ==========")

safe_params = model_params.copy()

print("Original:")
print(model_params)

print()

print("Copied:")
print(safe_params)

print("\nMemory IDs")
print(id(model_params))
print(id(safe_params))

print()

safe_params["optimizer"] = "Adam"

print("After modifying copied dictionary:")

print("Original:", model_params)
print("Copy    :", safe_params)

print()


# ==========================================================
# Example 3: clear()
# ==========================================================

"""
clear()

Removes all key-value pairs from the dictionary.
"""

print("========== clear() ==========")

temp_dictionary = safe_params.copy()

print("Before clear():")
print(temp_dictionary)

temp_dictionary.clear()

print()

print("After clear():")
print(temp_dictionary)

print()


# ==========================================================
# Example 4: update()
# ==========================================================

"""
update()

Merges another dictionary into the current dictionary.

If duplicate keys exist,
the new value replaces the old value.
"""

print("========== update() ==========")

base_config = {
    "batch_size": 32,
    "epochs": 10
}

training_config = {
    "learning_rate": 0.001,
    "units": 128,
    "epochs": 20
}

print("Before Update:")
print(base_config)

base_config.update(training_config)

print()

print("After Update:")
print(base_config)

print()


# ==========================================================
# Example 5: keys(), values(), items()
# ==========================================================

"""
Useful dictionary methods:

keys()   -> Returns all keys
values() -> Returns all values
items()  -> Returns key-value pairs
"""

print("========== Dictionary Methods ==========")

print("Keys:")
print(base_config.keys())

print()

print("Values:")
print(base_config.values())

print()

print("Items:")
print(base_config.items())

print()


# ==========================================================
# Example 6: Iterating Through a Dictionary
# ==========================================================

"""
There are three common ways to iterate through a dictionary.
"""

print("========== Iterating Keys ==========")

for key in base_config.keys():
    print(key)

print()

print("========== Iterating Values ==========")

for value in base_config.values():
    print(value)

print()

print("========== Iterating Items ==========")

for key, value in base_config.items():
    print(f"{key} : {value}")

print()


# ==========================================================
# Example 7: Membership Testing
# ==========================================================

"""
Check whether a key or value exists.
"""

print("========== Membership Testing ==========")

if "batch_size" in base_config:
    print("✅ 'batch_size' key exists.")

if 32 in base_config.values():
    print("✅ Value 32 exists.")

print()


# ==========================================================
# Example 8: Dictionary Union & Intersection
# ==========================================================

"""
Dictionary Views behave like sets.

Intersection (&)
Returns common keys.

Union (|)
Returns all unique keys.
"""

print("========== Union & Intersection ==========")

config_a = {
    "batch_size": 32,
    "optimizer": "Adam"
}

config_b = {
    "batch_size": 64,
    "optimizer": "Adam",
    "momentum": 0.9
}

common_keys = config_a.keys() & config_b.keys()

all_keys = config_a.keys() | config_b.keys()

print("Common Keys:")
print(common_keys)

print()

print("All Keys:")
print(all_keys)

print()


# ==========================================================
# Example 9: Removing Dictionary Items
# ==========================================================

"""
pop(key)
Removes a specific key.

popitem()
Removes the last inserted key-value pair.

clear()
Removes everything.
"""

print("========== Removing Items ==========")

employee = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print("Original Dictionary:")
print(employee)

print()

removed_age = employee.pop("age")

print("Removed Value:", removed_age)
print(employee)

print()

removed_item = employee.popitem()

print("Removed Item:", removed_item)
print(employee)

print()

employee.clear()

print("After clear():")
print(employee)

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Assignment shares the same dictionary object.
✔ copy() creates a separate dictionary.
✔ update() merges dictionaries.
✔ keys() returns all keys.
✔ values() returns all values.
✔ items() returns key-value pairs.
✔ Iterate using keys(), values(), or items().
✔ pop() removes a specific key.
✔ popitem() removes the last inserted item.
✔ clear() removes all items.
"""

print("🎉 Day 09 - Dictionary Operations Practice Completed!")