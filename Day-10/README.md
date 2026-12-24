# 🐍 Day 10 - Dictionary Comprehensions & Boolean Operatios & Logical Operators

![img.png](img.png)

## 📚 Overview

In Day 10, I learned how to write cleaner Python code using **Dictionary Comprehensions**, work with **Boolean values**, and use **Logical Operators** to make decisions in programs.

These concepts are widely used in APIs, AI applications, automation scripts, and everyday Python programming.

---

# 🎯 Learning Objectives

By the end of this session, I learned:

- Create dictionaries using comprehensions
- Create sets using comprehensions
- Use the `zip()` function
- Understand Boolean values (`True` and `False`)
- Work with truthy and falsy values
- Use logical operators (`and`, `or`, `not`)
- Build conditional expressions for decision making

---

# 📝 Concepts Covered

## 📖 Dictionary Comprehensions

Dictionary comprehensions provide a short and readable way to create dictionaries.

### Syntax

```python
{key: value for item in iterable if condition}
```

Practiced:

- Creating new dictionaries
- Modifying dictionary values
- Filtering dictionary data
- Creating sets using comprehensions

---

## 🔗 The `zip()` Function

The `zip()` function combines two or more iterables into pairs.

Example:

```python
years = [2022, 2023]
sales = [50000, 75000]

result = dict(zip(years, sales))
```

Useful for creating dictionaries from multiple lists.

---

## ✅ Boolean Values

Python has two Boolean values:

- `True`
- `False`

Boolean values are commonly used in conditions and comparisons.

Also learned:

- `True` behaves like `1`
- `False` behaves like `0`
- Empty strings evaluate to `False`
- Non-empty strings evaluate to `True`

---

## 🔀 Logical Operators

Python provides three logical operators:

### `and`

Returns `True` only if **both** conditions are true.

### `or`

Returns `True` if **at least one** condition is true.

### `not`

Reverses a Boolean value.

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [dict_comprehensions.py](./dict_comprehensions.py) | Set comprehensions, dictionary comprehensions, filtering, and the `zip()` function |
| 📄 [boolean_operations.py](./boolean_operations.py) | Boolean values, truthy and falsy values |
| 📄 [logical_operators.py](./logical_operators.py) | Logical `and`, `or`, and `not` operators |

---

# 🎯 Day 10 Outcome

After completing Day 10, I understand:

- ✅ Dictionary comprehensions
- ✅ Set comprehensions
- ✅ Using `zip()` to create dictionaries
- ✅ Boolean values
- ✅ Truthy and falsy values
- ✅ Logical operators (`and`, `or`, `not`)
- ✅ Decision-making using conditions

---

# 🚀 Key Takeaway

Dictionary comprehensions make Python code cleaner and more efficient, while Boolean values and logical operators form the foundation of decision-making in programming. These concepts are essential for writing real-world Python applications, including APIs, automation scripts, AI systems, and data processing workflows.