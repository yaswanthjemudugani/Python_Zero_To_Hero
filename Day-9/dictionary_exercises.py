"""
=============================================================
Day 09 - Python Dictionaries (Basics)
=============================================================

Objective:
Learn the fundamentals of Python Dictionaries, including
creating dictionaries, accessing values, updating data,
using safe lookups, and working with nested dictionaries.

Topics Covered:
1. Creating Dictionaries
2. Dictionary Key Rules
3. Accessing Values
4. Using get() for Safe Lookup
5. Updating Dictionary Values
6. Nested Dictionaries

Expected Outcome:
- Understand dictionary structure.
- Learn how key-value pairs work.
- Access values safely.
- Update dictionary entries.
- Work with nested dictionaries.

=============================================================
"""

# ==========================================================
# Example 1: Creating a Dictionary
# ==========================================================

"""
A Dictionary stores data as key-value pairs.

Features:
✔ Mutable
✔ Keys must be unique
✔ Keys must be immutable
✔ Values can be any data type
"""

model_config = {
    "model_name": "GPT-4",
    "layers": 96,
    "parameters": "200B",
    10: "Ten",
    (1, 2): 0.8,
    True: "Active",
    "supported_languages": ["Python", "Java", "Go"]
}

print("========== Dictionary Basics ==========")

print(model_config)
print("Type   :", type(model_config))
print("Length :", len(model_config))

print()


# ==========================================================
# Example 2: Creating a Dictionary with Duplicate Keys
# ==========================================================

"""
Dictionary keys must be unique.

If duplicate keys are defined,
the last value overwrites the previous one.
"""

hyperparameters = {
    "learning_rate": 0.0001,
    "dropout_rate": 0.3,
    "optimizer": "SGD",
    "dropout_rate": 0.6
}

print("========== Duplicate Keys ==========")

print(hyperparameters)

print()

print("Notice:")
print("The second 'dropout_rate' overwrites the first value.")

print()


# ==========================================================
# Example 3: Accessing Dictionary Values
# ==========================================================

"""
Dictionary values are accessed using their keys.

Syntax:

dictionary[key]
"""

print("========== Accessing Values ==========")

print("Optimizer      :", hyperparameters["optimizer"])
print("Learning Rate  :", hyperparameters["learning_rate"])

print()


# ==========================================================
# Example 4: Safe Access using get()
# ==========================================================

"""
Using [] with a missing key raises KeyError.

get() safely returns:

• The value if the key exists.
• A default value if the key is missing.
"""

print("========== Safe Lookup ==========")

print(hyperparameters.get("dropout_rate"))

print(
    hyperparameters.get(
        "activation_function",
        "Key Not Found"
    )
)

print()


# ==========================================================
# Example 5: Updating Dictionary Values
# ==========================================================

"""
Existing values can be updated simply by assigning
a new value to an existing key.
"""

print("========== Updating Values ==========")

print("Before Update:")

print(hyperparameters)

hyperparameters["optimizer"] = "Adam"

print()

print("After Update:")

print(hyperparameters)

print()


# ==========================================================
# Example 6: Nested Dictionaries
# ==========================================================

"""
A Dictionary can contain another Dictionary.

These are called Nested Dictionaries.

Access nested values using multiple keys.
"""

pipeline_config = {
    "GPT-4": {
        "layers": 48,
        "parameters": "175B",
        "attention_heads": 96
    },

    "BERT": {
        "layers": 24,
        "parameters": "345M",
        "attention_heads": 16
    },

    "Opus-4": {
        "layers": 46,
        "parameters": "300B",
        "attention_heads": 25
    }
}

print("========== Nested Dictionaries ==========")

print(
    "BERT Parameters :",
    pipeline_config["BERT"]["parameters"]
)

print(
    "GPT-4 Layers    :",
    pipeline_config["GPT-4"]["layers"]
)

print(
    "Opus-4 Parameters:",
    pipeline_config["Opus-4"]["parameters"]
)

print()


# ==========================================================
# Example 7: Dictionary Key Rules
# ==========================================================

"""
Allowed Dictionary Keys:

✔ Strings
✔ Integers
✔ Floats
✔ Tuples
✔ Booleans
✔ Frozen Sets

Not Allowed:

❌ Lists
❌ Dictionaries
❌ Sets

Reason:
Dictionary keys must be immutable.
"""

print("========== Dictionary Key Rules ==========")

print("✔ String Keys")
print("✔ Integer Keys")
print("✔ Tuple Keys")
print("✔ Boolean Keys")

print()

print("❌ Lists cannot be used as dictionary keys.")

# Example (Uncomment to see the error)

# invalid_dict = {
#     [1, 2, 3]: "Python"
# }

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Dictionaries store data as key-value pairs.
✔ Keys must be unique.
✔ Keys must be immutable.
✔ Values can be any data type.
✔ Access values using keys.
✔ Use get() for safe lookups.
✔ Existing values can be updated.
✔ Dictionaries can contain nested dictionaries.
"""

print("🎉 Day 09 - Dictionary Basics Practice Completed!")