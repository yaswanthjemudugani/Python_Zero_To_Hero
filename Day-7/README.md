# 🐍 Day 07 - List Operations, Iteration, Copying, & List Comprehensions

![img.png](img.png)

## 📚 Overview

In Day 07, I learned advanced operations on Python Lists, including list concatenation, iteration, copying lists, membership testing, and list comprehensions.

These concepts help write cleaner, shorter, and more efficient Python code.

---

# 📝 Concepts Covered

## 🔗 List Concatenation

Python provides multiple ways to combine lists.

- `+` creates a **new list**
- `+=` modifies the **existing list**

---

## 🔁 List Iteration

Use a `for` loop to access each element in a list.

Example:

```python
for item in my_list:
    print(item)
```

---

## 🔍 Membership Testing

The `in` operator checks whether an element exists in a list.

Example:

```python
if "Python" in languages:
    print("Found")
```

---

## 📋 List References & Copying

Assigning one list to another shares the same memory.

```python
list_b = list_a
```

Use `copy()` to create a separate list.

```python
list_c = list_a.copy()
```

---

## ⚡ List Comprehensions

List comprehensions provide a shorter and more Pythonic way to create lists.

Syntax:

```python
[expression for item in iterable if condition]
```

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [list_iterations_comprehensions.py](list_iterations_comprehensions.py) | Covering list concatenation, iteration, copying, and list comprehensions |


---

# 🚀 Key Takeaway

List comprehensions are one of Python's most powerful features. They help write cleaner, faster, and more readable code, making them widely used in automation, data analysis, APIs, and AI applications.