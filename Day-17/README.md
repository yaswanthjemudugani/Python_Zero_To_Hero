# 🐍 Day-17 Exception Handling

![img.png](img.png)

---

# 📚 Overview

During **Day-17**, I learned how to handle runtime errors in Python using exception handling.

This helps prevent programs from crashing unexpectedly and allows errors to be handled gracefully.

---

# 📚 Topics Covered

## 1️⃣ Types of Errors

Learned the difference between:

- Syntax Errors
- Runtime Errors

Examples:

- `SyntaxError`
- `ZeroDivisionError`
- `FileNotFoundError`
- `TypeError`
- `ValueError`

---

## 2️⃣ Exception Handling

Practiced the complete exception handling structure:

- `try`
- `except`
- `else`
- `finally`

Also learned when each block is executed.

---

## 3️⃣ Handling Multiple Exceptions

Practiced handling different runtime errors using multiple `except` blocks.

Examples:

- `FileNotFoundError`
- `ZeroDivisionError`
- Generic `Exception`

---

## 4️⃣ Program Flow

Understood the execution flow of:

```
try
   ↓
except (if error occurs)
   ↓
else (if no error occurs)
   ↓
finally (always executes)
```

---

## 📂 Files

| File | Description |
|------|-------------|
| 📄 [exception_handling.py](./exception_handling.py) | Demonstrates runtime errors, `try`, `except`, `else`, `finally`, and handling multiple exceptions. |

---

# 🎯 Outcome

By the end of Day-17, I can:

- ✅ Identify different types of errors
- ✅ Handle runtime exceptions gracefully
- ✅ Prevent program crashes
- ✅ Use `try-except-else-finally`
- ✅ Handle multiple exception types
- ✅ Write more reliable Python programs

---

# 💡 Best Practices

- ✔ Catch specific exceptions before generic exceptions.
- ✔ Keep only risky code inside the `try` block.
- ✔ Use `else` for code that should run only when no exception occurs.
- ✔ Use `finally` for cleanup tasks like closing files or database connections.
- ✔ Avoid using a generic `except` unless necessary.

---

# 🚀 Next Steps

Python Fundamentals Completed! 🎉

Next, we'll move on to Intermediate/Advanced Python topics and build more real-world applications.