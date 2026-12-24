"""
=============================================================
Day 10 - Dictionary & Set Comprehensions
=============================================================

Objective:
Learn how to create Sets and Dictionaries using
Comprehensions, perform filtering, transform data,
and use the zip() function to combine multiple lists.

Topics Covered:
1. Set Comprehensions
2. Dictionary Comprehensions
3. Filtering Dictionaries
4. Using zip()
5. Real-World Examples

Expected Outcome:
- Write cleaner and shorter Python code.
- Transform existing collections.
- Filter data efficiently.
- Create dictionaries from multiple lists.

=============================================================
"""

# ==========================================================
# What is a Comprehension?
# ==========================================================

"""
A comprehension is a concise way to create a new collection.

General Syntax:

[expression for item in iterable if condition]

Python supports comprehensions for:

✔ Lists
✔ Sets
✔ Dictionaries
"""

print("========== Python Comprehensions ==========\n")


# ==========================================================
# Example 1: Set Comprehension
# ==========================================================

"""
Set Comprehensions create a new set.

Example:
Convert all names to Title Case.

Notice that duplicate values are automatically removed
because sets only store unique values.
"""

print("========== Set Comprehension ==========")

names = {
    "alice",
    "BOB",
    "charlie",
    "DAVE"
}

formatted_names = {
    name.capitalize()
    for name in names
}

print("Original Names:")
print(names)

print()

print("Formatted Names:")
print(formatted_names)

print()


# ==========================================================
# Example 2: Dictionary Comprehension
# ==========================================================

"""
Dictionary Comprehensions create dictionaries
using a single line of code.

Syntax:

{
    key_expression: value_expression
    for key, value in dictionary.items()
}
"""

print("========== Dictionary Comprehension ==========")

hyperparameters = {
    "layers": 3,
    "units": 256,
    "dropout": 0.2
}

print("Original Dictionary:")
print(hyperparameters)

print()

# Double every value
double_values = {
    key: value * 2
    for key, value in hyperparameters.items()
}

print("Values Doubled:")
print(double_values)

print()


# ==========================================================
# Example 3: Dictionary Filtering
# ==========================================================

"""
Comprehensions can include conditions.

Only include items whose values are greater than 0.2.
"""

print("========== Dictionary Filtering ==========")

filtered_parameters = {
    key.upper(): value
    for key, value in hyperparameters.items()
    if value > 0.2
}

print(filtered_parameters)

print()


# ==========================================================
# Example 4: Using zip()
# ==========================================================

"""
zip() combines multiple iterables together.

It is commonly used to create dictionaries
from two lists.
"""

print("========== zip() Function ==========")

years = [
    2020,
    2021,
    2022
]

dataset_sizes = [
    10000,
    25000,
    50000
]

datasets = dict(
    zip(years, dataset_sizes)
)

print(datasets)

print()


# ==========================================================
# Example 5: Real-World Example
# ==========================================================

"""
Calculate 15% profit from yearly sales.

Dictionary comprehensions are frequently used
for financial calculations and reports.
"""

print("========== Profit Calculation ==========")

sales = {
    2022: 50000,
    2023: 75000,
    2024: 100000
}

profit = {
    year: revenue * 0.15
    for year, revenue in sales.items()
}

print("Sales:")
print(sales)

print()

print("15% Profit:")
print(profit)

print()


# ==========================================================
# Example 6: Filtering AI Model Configurations
# ==========================================================

"""
Real-world example:

Select only AI models that have
more than 20 billion parameters.
"""

print("========== AI Model Filtering ==========")

ai_models = {
    "GPT-4": 200,
    "Claude": 175,
    "Gemini": 150,
    "TinyLLM": 7
}

large_models = {
    model: parameters
    for model, parameters in ai_models.items()
    if parameters > 20
}

print(large_models)

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Set comprehensions create sets.
✔ Dictionary comprehensions create dictionaries.
✔ Conditions can filter data.
✔ zip() combines multiple iterables.
✔ Comprehensions produce cleaner and more readable code.
✔ Widely used in APIs, AI, automation, and data processing.
"""

print("🎉 Day 10 - Dictionary Comprehension Practice Completed!")