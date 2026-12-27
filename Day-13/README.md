# 🐍 Day-13 Functions: Arguments & Return Statements

![img.png](img.png)

---

# 📚 Overview

Functions are reusable blocks of code that perform a specific task.

Instead of writing the same code multiple times, we can place it inside a function and call it whenever needed. Functions improve code readability, reduce duplication, and make applications easier to maintain.

In this lesson, I learned different types of function arguments, how the `return` statement works, and how to return multiple values from a function.

---

# 📚 Topics Covered

During Day-13, I practiced:

- 🛠️ Designing reusable functions
- 📥 Function parameters and arguments
- 🔢 Positional arguments
- 🏷️ Keyword (named) arguments
- ⚙️ Default arguments
- ⭐ Arbitrary positional arguments (`*args`)
- 📖 Arbitrary keyword arguments (`**kwargs`)
- 🔙 Returning values using `return`
- 📦 Returning multiple values
- 🎁 Tuple packing and unpacking
- 🚧 Using `pass` as a placeholder

---

# 📝 Concepts Practiced

## 🏗️ Function Design

Every function should answer three questions:

1. **What should the function do?**
2. **What inputs are required?**
3. **What should it return?**

Example:

```python
def add(a, b):
    return a + b
```

---

# 📥 Function Arguments

Functions receive data through **arguments**.

Python supports **five types of arguments**.

---

## 1️⃣ Positional Arguments

Arguments are assigned based on their order.

```python
display_weather(30, 75, 15)
```

✔ Order is important.

---

## 2️⃣ Keyword Arguments

Arguments are passed using parameter names.

```python
display_weather(
    humidity=75,
    temp=30,
    wind_speed=15
)
```

✔ Order does not matter.

---

## 3️⃣ Default Arguments

Parameters can have default values.

```python
def greet(name="Guest"):
    print(name)
```

If no value is provided, Python uses the default.

---

## 4️⃣ Arbitrary Positional Arguments (`*args`)

`*args` allows a function to receive any number of positional arguments.

```python
def total(*numbers):
    print(numbers)
```

Python stores them inside a **tuple**.

---

## 5️⃣ Arbitrary Keyword Arguments (`**kwargs`)

`**kwargs` accepts any number of named arguments.

```python
def profile(**details):
    print(details)
```

Python stores them inside a **dictionary**.

---

# 🔙 Return Statement

The `return` keyword sends a value back to the caller.

Example:

```python
def add(a, b):
    return a + b
```

Once `return` executes, the function immediately stops.

Any code written after `return` will never execute.

---

# 📦 Returning Multiple Values

Python allows returning multiple values.

```python
def calculate(x):
    return x, x**2, x**3
```

Python automatically packs these values into a tuple.

---

# 🎁 Tuple Unpacking

Returned values can be unpacked into separate variables.

```python
number, square, cube = calculate(5)
```

Each variable receives one value.

---

# 🚧 The `pass` Statement

`pass` is a placeholder used when a function has no implementation yet.

Example:

```python
def future_feature():
    pass
```

This avoids syntax errors while developing.

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [function_arguments.py](./function_arguments.py)| Function arguments, including positional, keyword, default, `*args`, and `**kwargs`. |
| 📄 [function_return_stmts.py](./function_return_stmts.py)| Return statement, return multiple values, unpack tuples, and use `pass` as a placeholder. |

---


# 🎯 Outcome

By the end of Day-13, I can:

- ✅ Design reusable functions
- ✅ Use all five argument types
- ✅ Work with `*args` and `**kwargs`
- ✅ Return values from functions
- ✅ Return multiple values
- ✅ Unpack tuples
- ✅ Write cleaner and reusable code

---

# 🚀 Key Takeaway

Functions are one of the most powerful features of Python.

They help organize code into reusable, modular blocks, making programs easier to read, maintain, and scale.

A strong understanding of function arguments and return values is essential before learning Object-Oriented Programming (OOP), APIs, web frameworks like Flask and FastAPI, and AI application development.