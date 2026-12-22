# 🐍 Day 05 - String Formatting & List Basics

<img width="2752" height="1495" alt="image" src="https://github.com/user-attachments/assets/7b5f8d35-3bb9-4971-8a03-fd6169cb3cd5" />


## 📚 Topics Covered

In Day 05, I learned how to format strings efficiently using **f-strings** and explored the fundamentals of **Python Lists**, including creating, accessing, modifying, and performing common list operations.

---

# 📝 Concepts Practiced

## ✨ String Formatting

Python provides multiple ways to combine strings.

### String Concatenation

- Uses the `+` operator
- Requires explicit conversion using `str()` for non-string values

Example:

```python
message = "Hello " + name + " " + str(version)
```

---

### 🚀 F-Strings

F-Strings provide a cleaner and more readable way to format strings.

Example:

```python
print(f"Hello from {model_name} - {version}!")
```

### Benefits

- More readable
- Faster than string concatenation
- Automatically converts variables to strings
- Supports formatting expressions

---

### 🔢 Number Formatting

Control the number of decimal places using format specifiers.

Example:

```python
print(f"{total_cost:.2f}")
```

Output:

```text
0.12
```

---

# 📋 Python Lists

A **List** is an ordered and mutable collection that can store multiple values of different data types.

Example:

```python
languages = ["Python", "Java", "Go"]
```

Lists can contain:

- Strings
- Integers
- Floats
- Booleans
- Nested Lists

---

# 🔍 List Indexing

Lists support both positive and negative indexing.

Example:

```python
languages[0]
languages[-1]
```

---

# ✏️ Updating List Elements

Lists are mutable, meaning their values can be changed after creation.

Example:

```python
languages[0] = "Python 3"
```

---

# ➕ Adding Elements

Common methods:

| Method | Purpose |
|--------|---------|
| `append()` | Add a single element to the end |
| `extend()` | Add multiple elements from another iterable |
| `insert()` | Insert an element at a specific index |

---

# ➖ Removing Elements

Common methods:

| Method | Purpose |
|--------|---------|
| `pop()` | Remove and return an element |
| `clear()` | Remove all elements |

---

# 🧩 Nested Lists

Lists can contain other lists.

Example:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]
```

Nested indexing:

```python
matrix[1][2]
```

---

# 9️⃣ Reversing & Sorting Lists

Useful methods for organizing list data.

| Method | Description |
|--------|-------------|
| `.reverse()` | Reverses the list in place |
| `.sort()` | Sorts the list in ascending order |
| `.sort(reverse=True)` | Sorts the list in descending order |

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [string_format.py](./string_format.py) | Covering string concatenation, f-strings, and number formatting |
| 📄 [list_basics.py](./list_basics.py) | Covering list creation, indexing, updating, appending, and nested lists |
| 📄 [list_operations.py](./list_operations.py) | Covering common list methods like append(), extend(), insert(), pop(), and clear() |

---

# 🚀 Key Takeaway

Python Lists are one of the most important data structures used in:

- 📊 Data Processing
- 🌐 API Responses
- 🤖 AI & Machine Learning
- 📄 JSON Data
- ⚙️ Automation Scripts

Understanding lists and string formatting is essential for writing clean, efficient, and scalable Python programs.
