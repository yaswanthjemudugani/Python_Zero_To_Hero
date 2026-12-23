# 🐍 Day 08 - Tuples & Sets

![img.png](img.png)

## 📚 Overview

In Day 08, I learned about **Tuples** and **Sets**, two important built-in Python data structures.

- **Tuples** are ordered and immutable collections.
- **Sets** are unordered collections that store only unique values.

---

# 🎯 Learning Objectives

By the end of this session, I learned:

- Create and use tuples
- Access tuple elements using indexing
- Perform tuple unpacking
- Slice tuples
- Convert between lists and tuples
- Create and use sets
- Remove duplicate values using sets
- Perform common set operations
- Understand immutable sets using `frozenset`

---

# 📝 Concepts Covered

## 📦 Tuples

A **Tuple** is an ordered and immutable collection.

### Features

- Ordered
- Immutable (cannot be modified)
- Allows duplicate values
- Supports indexing and slicing

Example:

```python
location = (37.7749, -122.4194)
```

---

## 🔄 Tuple Operations

Practiced:

- Creating tuples
- Accessing elements using indexing
- Tuple unpacking
- Nested tuples
- Iterating through tuples
- Membership testing using `in`
- Tuple slicing
- Converting between `list()` and `tuple()`

---

## 🎯 Sets

A **Set** is an unordered collection of unique values.

### Features

- Unordered
- Mutable
- Stores only unique elements
- Does not support indexing

Example:

```python
numbers = {1, 2, 3, 4}
```

---

## ⚙️ Set Operations

Practiced:

- Creating sets
- Removing duplicate values
- Adding elements using `add()`
- Removing elements using `remove()`
- Adding multiple elements using `update()`
- Membership testing using `in`
- Iterating through a set

---

## ❄️ Frozen Sets

A **Frozen Set** is an immutable version of a set.

Example:

```python
numbers = frozenset([1, 2, 3])
```

Once created, its values cannot be modified.

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [tuple_exercises.py](./tuple_exercises.py) | Practice examples covering tuple creation, indexing, unpacking, slicing, and conversions |
| 📄 [set_exercises.py](./set_exercises.py) | Practice examples covering set creation, uniqueness, set methods, and frozen sets |

---

# 🎯 Day 08 Outcome

After completing Day 08, I understand:

- ✅ Tuple fundamentals
- ✅ Tuple unpacking
- ✅ Tuple slicing
- ✅ List and tuple conversions
- ✅ Set fundamentals
- ✅ Removing duplicate values
- ✅ Common set methods
- ✅ Frozen sets and immutability

---

# 🚀 Key Takeaway

Tuples are ideal for storing **fixed data**, while Sets are perfect for handling **unique values** and performing fast membership checks. Both are essential data structures used frequently in Python, data processing, automation, and AI applications.