# 🐍 Day 11 - Conditional Statements & Iteration & For Loops

![img.png](img.png)

## 📚 Overview

In Day 11, I learned how to make decisions in Python using **Conditional Statements** and how to repeat tasks using **For Loops**.

These concepts are the foundation of programming and are widely used in automation, APIs, AI applications, data processing, and everyday Python development.

---

# 🎯 Learning Objectives

By the end of this session, I learned how to:

- Use `if`, `elif`, and `else` statements
- Write nested conditional statements
- Understand the importance of indentation
- Iterate through lists using `for` loops
- Filter data inside loops
- Use the `range()` function
- Generate sequences of numbers
- Ignore unused loop variables using `_`

---

# 📝 Concepts Covered

## 🔀 Conditional Statements

Conditional statements allow a program to make decisions based on conditions.

Python provides:

- `if`
- `elif`
- `else`

Example:

```python
if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")
```

### Nested Conditions

One `if` statement can contain another `if` statement.

This is useful for handling multiple levels of decision-making, such as grading systems and validations.

---

## 📏 Indentation in Python

Python uses **indentation** (spaces) to define code blocks.

Example:

```python
if condition:
    print("Executed")
```

> ✅ Proper indentation is mandatory in Python.

---

## 🔁 For Loops

A `for` loop is used to iterate over sequences such as:

- Lists
- Tuples
- Strings
- Dictionaries
- Sets

Example:

```python
for item in items:
    print(item)
```

---

## 🔍 Filtering Data

Conditions can be used inside loops to filter specific values.

Example:

- Filter AI-related tweets
- Find excellent feedback
- Detect high temperature readings

---

## 🔢 The `range()` Function

The `range()` function generates a sequence of numbers.

### Syntax

```python
range(start, stop, step)
```

Examples:

```python
range(5)

range(1, 10)

range(2, 20, 2)
```

> The `stop` value is **not included**.

---

## 📋 Converting a Range to a List

A range object can be converted into a list.

Example:

```python
numbers = list(range(1, 11))
```

---

## ➖ Ignoring Loop Variables

If the loop variable isn't needed, use `_`.

Example:

```python
for _ in range(5):
    print("Processing...")
```

This is considered a Python best practice.

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [if_else_conditions.py](./if_else_conditions.py) | Practice examples covering `if`, `elif`, `else`, nested conditions, and decision making |
| 📄 [iterations.py](./iterations.py) | Practice examples covering `for` loops, filtering, and iterating through collections |
| 📄 [for_loop_exercises.py](./for_loop_exercises.py) | Practice examples covering the `range()` function, number sequences, and repeated execution |

---

# 🎯 Day 11 Outcome

After completing Day 11, I can:

- ✅ Make decisions using conditional statements
- ✅ Write nested conditions
- ✅ Understand Python indentation
- ✅ Iterate through collections
- ✅ Filter data using loops
- ✅ Generate number sequences with `range()`
- ✅ Repeat tasks efficiently using `for` loops

---

# 🚀 Key Takeaway

Conditional statements help Python make decisions, while loops automate repetitive tasks. Together, they form the core of programming logic and are essential for building real-world applications, automation scripts, APIs, AI systems, and data processing workflows.