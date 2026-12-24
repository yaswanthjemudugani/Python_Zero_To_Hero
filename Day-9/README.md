# 🐍 Day 09 - Python Dictionaries

![img.png](img.png)

## 📚 Overview

In Day 09, I learned about **Python Dictionaries**, one of the most commonly used data structures for storing information as **key-value pairs**.

Dictionaries provide fast access to data and are widely used in APIs, JSON, configuration files, databases, and automation scripts.

---

# 🎯 Learning Objectives

By the end of this session, I learned:

- Create and use dictionaries
- Access values using keys
- Safely retrieve values using `get()`
- Update existing key-value pairs
- Work with nested dictionaries
- Copy and merge dictionaries
- Iterate through keys and values
- Remove dictionary items using built-in methods

---

# 📝 Concepts Covered

## 📖 Dictionary Basics

A **Dictionary** stores data as **key-value pairs**.

### Features

- Stores data as `key: value`
- Mutable (values can be updated)
- Keys must be unique
- Keys must be immutable
- Values can be of any data type

Example:

```python
student = {
    "name": "Alice",
    "age": 20
}
```

---

## 🔑 Accessing Values

Retrieve values using their keys.

Practiced:

- Accessing values using `[]`
- Safe access using `get()`
- Providing default values when a key is missing

---

## ✏️ Updating Dictionaries

Learned how to:

- Update existing values
- Add new key-value pairs
- Understand duplicate key behavior

---

## 📂 Nested Dictionaries

A dictionary can contain another dictionary as its value.

Example:

```python
models = {
    "GPT-4": {
        "layers": 96,
        "parameters": "200B"
    }
}
```

---

## 📋 Dictionary Operations

Practiced:

- Copying dictionaries using `copy()`
- Merging dictionaries using `update()`
- Retrieving keys using `keys()`
- Retrieving values using `values()`
- Retrieving key-value pairs using `items()`
- Iterating through dictionaries

---

## 🗑️ Removing Items

Learned the following methods:

- `pop()`
- `popitem()`
- `clear()`

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [dictionary_exercises.py](./dictionary_exercises.py) | Dictionary creation, accessing values, nested dictionaries, and updates |
| 📄 [dictionary_operations.py](./dictionary_operations.py) | Dictionary methods, copying, merging, iteration, and removal operations |

---

# 🎯 Day 09 Outcome

After completing Day 09, I understand:

- ✅ Dictionary fundamentals
- ✅ Key-value pairs
- ✅ Safe value retrieval using `get()`
- ✅ Updating dictionary values
- ✅ Nested dictionaries
- ✅ Copying and merging dictionaries
- ✅ Dictionary iteration
- ✅ Removing dictionary items

---

# 🚀 Key Takeaway

Python Dictionaries are one of the most powerful and frequently used data structures. They are ideal for storing structured information and are widely used in **JSON data**, **REST APIs**, **AI/ML applications**, **cloud automation**, **configuration management**, and **database operations**.