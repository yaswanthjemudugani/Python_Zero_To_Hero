# 🐍 Day 12 - While Loops & Functions Introduction

![img.png](img.png)

## 📚 Overview

In Day 12, I learned how to repeat tasks using **while loops**, control loop execution using **break**, **continue**, and **pass**, and organize reusable code using **functions**.

Functions help reduce code duplication, improve readability, and make programs easier to maintain.

---

# 🎯 Learning Objectives

By the end of this session, I learned how to:

- Use `while` loops
- Prevent infinite loops
- Use `break`
- Use `continue`
- Use `pass`
- Create functions using `def`
- Call (invoke) functions
- Write function docstrings
- Use Python's built-in `help()` function

---

# 📝 Concepts Covered

## 🔄 While Loops

A `while` loop repeatedly executes a block of code **as long as the condition remains True**.

### Syntax

```python
while condition:
    # code
```

A while loop usually requires:

- Starting value
- Condition
- Increment or decrement

Without updating the condition, the loop may become an **infinite loop**.

---

## ⚠️ Infinite Loops

An infinite loop never stops because its condition never becomes `False`.

Example:

```python
while True:
    print("Running...")
```

Infinite loops should only be used intentionally, such as in servers or applications waiting for user input.

---

## ⏭️ continue Statement

The `continue` statement skips the remaining code in the current iteration and moves to the next iteration.

Example:

```python
for number in range(5):
    if number == 2:
        continue

    print(number)
```

---

## 🛑 break Statement

The `break` statement immediately exits the loop.

Example:

```python
while True:
    text = input("Enter text: ")

    if text == "quit":
        break
```

---

## ⏸️ pass Statement

The `pass` statement does nothing.

It is commonly used as a placeholder while developing programs.

Example:

```python
for item in range(5):
    pass
```

---

## ⚙️ Functions

Functions allow us to write reusable blocks of code.

Instead of writing the same code repeatedly, we define it once and call it whenever needed.

### Syntax

```python
def function_name():
    print("Hello")
```

---

## 📞 Calling a Function

A function runs only when it is called.

Example:

```python
hello()
```

---

## 📖 Docstrings

A docstring is a description written inside a function using triple quotes.

Example:

```python
def hello():
    """
    Prints a greeting.
    """
```

Docstrings help explain what a function does.

They can also be viewed using:

```python
help(function_name)
```

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [while_loops.py](./while_loops.py) | While loops, break, continue, pass, nested loops, and loop control |
| 📄 [functions.py](./functions.py)| Function creation, function calls, reusable code, and docstrings |

---

# 🎯 Day 12 Outcome

After completing Day 12, I can:

- ✅ Write while loops
- ✅ Prevent infinite loops
- ✅ Use break, continue, and pass
- ✅ Create reusable functions
- ✅ Call functions
- ✅ Write docstrings
- ✅ Use help() to understand functions

---

# 🚀 Key Takeaway

While loops execute code based on conditions, making them ideal for situations where the number of iterations is unknown. Functions allow developers to rganize reusable code, improve readability, and reduce duplication. Together, these concepts form the foundation for building scalable Python applications, automation scripts, APIs, AI systems, and real-world software.