# ==========================================================
# PYTHON BUILT-IN DATA TYPES
# ==========================================================

# ----------------------------------------------------------
# 1. Numbers (int and float)
# ----------------------------------------------------------
# 8 bits = 1 byte

age = 25             # Integer Data Type
temparature = 12.3   # Float Data Type

print(age)
print(temparature)

# ----------------------------------------------------------
# 2. Boolean (True or False)
# ----------------------------------------------------------

Assign_PublicIP = True
Enable_Multi_AZ = False

print(age == 40)
print(age < 30)


# ----------------------------------------------------------
# 3. String (Ordered sequence of Unicode characters, stored in UTF-8 encoding)
# ----------------------------------------------------------

model_name = "Gemini OpenAI Anthropic"
print(model_name)
print(len(model_name))
print(type(model_name))
print(type(temparature))

# ----------------------------------------------------------
# 4. List (Ordered, mutable, index-based collection)
# ----------------------------------------------------------

person = ["RNS", 13, True, "Rise n Shine", True, 13]
print(person)
print(type(person))
print(len(person))

# ----------------------------------------------------------
# 5. Tuple (Ordered, immutable collection)
# ----------------------------------------------------------

coordinates = (40.3, 54.7)

print(coordinates)
print(type(coordinates))
print(len(coordinates))

# ----------------------------------------------------------
# 6. Set (Unordered collection containing unique values and Duplicate values are removed automatically)
# ----------------------------------------------------------

ip_addresses = {'100.0.0.1', '80.1.1.2', '5.6.1.4', '5.6.1.4'}

print(ip_addresses)
print(type(ip_addresses))
print(len(ip_addresses))

# ----------------------------------------------------------
# 7. Dictionary (Mutable collection of key-value pairs and Duplicate keys are overwritten)
# ----------------------------------------------------------

employee = {"name":"Rns", "age": 13, "is_permanent": True, "age": 14}

print(employee)
print(type(employee))
print(len(employee))

# ==========================================================
# Summary of Python Built-in Data Types
# ==========================================================

# int          -> Whole numbers
# float        -> Decimal numbers
# bool         -> True / False
# str          -> Text values
# list         -> Ordered, mutable collection
# tuple        -> Ordered, immutable collection
# set          -> Unordered, unique values
# dict         -> Key-value pairs

# ==========================================================
# Useful Built-in Functions
# ==========================================================

# type() -> Returns the object's data type
# len()  -> Returns the number of elements
# id()   -> Returns the object's memory address


# ==========================================================
# KEY OPERATORS
# ==========================================================

# ----------------------------------------------------------
# 1. Assignment Operator
# ----------------------------------------------------------

a = 5
print(a)

a = a + 2
print(a)

# ----------------------------------------------------------
# 2. Augmented Assignment Operators
# ----------------------------------------------------------

a += 2      # a = a + 2
print(a)

a -= 4      # a = a - 4
print(a)

a *= 10     # a = a * 10
print(a)

# Increment and Decrement

a += 1
print(a)

a -= 1
print(a)

# ==========================================================
# 3. Comparison Operators
# ==========================================================

a, b = 10, 5

print(a == b)
print(a > b)

# ==========================================================
# 4. Mutable vs Immutable Objects
# ==========================================================

# Immutable Example

a = 15
print(id(a))

a = 20
print(id(a))

# Mutable Example

numbers = [1, 2, 3]

print(numbers)
print(id(numbers))

numbers.append(4)

print(numbers)
print(id(numbers))
