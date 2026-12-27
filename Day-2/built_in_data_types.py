"""
=============================================================
Day 2 - Python Built-in Data Types & Operators
=============================================================

Objective:
Understand Python's built-in data types, how to check data
types, use common operators, and understand mutable vs
immutable objects.

Topics Covered:
1. Numbers (int, float)
2. Boolean values
3. Strings
4. Lists
5. Tuples
6. Sets
7. Dictionaries
8. Built-in functions
9. Operators
10. Mutable vs Immutable objects

=============================================================
"""


# ==========================================================
# 1. Numbers (int and float)
# ==========================================================

"""
Python supports different types of numbers:

int   -> Whole numbers
float -> Decimal numbers

Example:
25  -> int
12.3 -> float
"""

print("\n========== Numbers ==========")

age = 25                 # Integer
temperature = 12.3       # Float

print("Age :", age)
print("Temperature :", temperature)

print(type(age))
print(type(temperature))


# ==========================================================
# 2. Boolean Data Type
# ==========================================================

"""
Boolean represents logical values:

True
False

Used mainly in conditions and decision making.
"""

print("\n========== Boolean ==========")

assign_public_ip = True
enable_multi_az = False

print(assign_public_ip)
print(enable_multi_az)

print(age == 40)
print(age < 30)


# ==========================================================
# 3. String Data Type
# ==========================================================

"""
String stores text values.

Strings are:
- Ordered
- Immutable
- Stored as Unicode characters
"""

print("\n========== String ==========")

model_name = "Gemini OpenAI Anthropic"

print(model_name)
print("Length :", len(model_name))

print(type(model_name))


# ==========================================================
# 4. List Data Type
# ==========================================================

"""
List:

- Ordered collection
- Mutable (can be changed)
- Allows duplicate values
- Supports indexing
"""

print("\n========== List ==========")

person = [
    "RNS",
    13,
    True,
    "Rise n Shine",
    True,
    13
]

print(person)

print(type(person))
print("Length :", len(person))


# ==========================================================
# 5. Tuple Data Type
# ==========================================================

"""
Tuple:

- Ordered collection
- Immutable (cannot be changed)
- Allows duplicate values
"""

print("\n========== Tuple ==========")

coordinates = (40.3, 54.7)

print(coordinates)

print(type(coordinates))
print("Length :", len(coordinates))


# ==========================================================
# 6. Set Data Type
# ==========================================================

"""
Set:

- Unordered collection
- Stores only unique values
- Duplicate values are removed automatically
"""

print("\n========== Set ==========")

ip_addresses = {
    '100.0.0.1',
    '80.1.1.2',
    '5.6.1.4',
    '5.6.1.4'
}

print(ip_addresses)

print(type(ip_addresses))
print("Length :", len(ip_addresses))


# ==========================================================
# 7. Dictionary Data Type
# ==========================================================

"""
Dictionary:

- Stores data as key:value pairs
- Mutable
- Keys must be unique
- Duplicate keys overwrite previous values
"""

print("\n========== Dictionary ==========")

employee = {
    "name": "RNS",
    "age": 13,
    "is_permanent": True,
    "age": 14
}

print(employee)

print(type(employee))
print("Length :", len(employee))


# ==========================================================
# Python Built-in Data Types Summary
# ==========================================================

"""
int      -> Whole numbers
float    -> Decimal numbers
bool     -> True / False
str      -> Text values
list     -> Ordered, mutable collection
tuple    -> Ordered, immutable collection
set      -> Unordered, unique values
dict     -> Key-value pairs
"""


# ==========================================================
# Built-in Functions
# ==========================================================

print("\n========== Built-in Functions ==========")

"""
type()
Returns the object's data type

len()
Returns number of elements

id()
Returns memory location of object
"""

sample = "Python"

print(type(sample))
print(len(sample))
print(id(sample))


# ==========================================================
# Operators
# ==========================================================


# ----------------------------------------------------------
# 1. Assignment Operator
# ----------------------------------------------------------

print("\n========== Assignment Operator ==========")

a = 5

print(a)

a = a + 2

print(a)


# ----------------------------------------------------------
# 2. Augmented Assignment Operators
# ----------------------------------------------------------

print("\n========== Augmented Operators ==========")

a += 2       # a = a + 2
print(a)

a -= 4       # a = a - 4
print(a)

a *= 10      # a = a * 10
print(a)


# Increment

a += 1

print("After Increment :", a)


# Decrement

a -= 1

print("After Decrement :", a)


# ----------------------------------------------------------
# 3. Comparison Operators
# ----------------------------------------------------------

print("\n========== Comparison Operators ==========")

a = 10
b = 5

print("Equal :", a == b)
print("Greater :", a > b)
print("Less :", a < b)


# ==========================================================
# Mutable vs Immutable Objects
# ==========================================================


print("\n========== Immutable Example ==========")

"""
Immutable objects cannot be modified.

Changing the value creates a new object
with a different memory address.
"""

number = 15

print("Before :", id(number))

number = 20

print("After :", id(number))


print("\n========== Mutable Example ==========")

"""
Mutable objects can be modified without
creating a new object.
"""

numbers = [1, 2, 3]

print(numbers)

print("Before :", id(numbers))

numbers.append(4)

print(numbers)

print("After :", id(numbers))


# ==========================================================
# Day 2 Summary
# ==========================================================

"""
Key Takeaways:

✔ Python has multiple built-in data types.
✔ Lists and dictionaries are mutable.
✔ Tuples and strings are immutable.
✔ Sets store unique values.
✔ Dictionaries store key-value pairs.
✔ type(), len(), and id() are useful built-in functions.
✔ Operators help perform calculations and comparisons.
✔ Understanding mutable and immutable objects is important
  for memory management and debugging.
"""

print("\n🎉 Day 2 - Python Data Types Completed!")