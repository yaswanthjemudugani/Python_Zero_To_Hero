# 🐍 Day-14 Lambda Functions, Dictionary Packing/Unpacking & Variable Scope

![img.png](img.png)

---

# 📚 Overview

During Day-14, I have learned advanced function concepts in Python, including:

- Anonymous functions using `lambda`
- Passing dictionary data using packing and unpacking
- Understanding variable scope and namespaces

---

# 📚 Topics Covered

## 1️⃣ Lambda Functions (Anonymous Functions)

Lambda functions are small anonymous functions created using the `lambda` keyword.

### Normal Function:

```python
def add(a, b):
    return a + b
```

### Lambda Equivalent:

```python
lambda a, b: a + b
```

Syntax:

```python
lambda parameters: expression
```

---

# ✨ Lambda Function Features

- No function name required
- No `return` keyword required
- Usually used for short one-line operations
- Can accept multiple parameters
- Can have default values

Example:

```python
square = lambda x: x ** 2

print(square(5))
```

---

# 🔄 Lambda with Sorting

Lambda functions are commonly used as sorting keys.

Example:

```python
friends.sort(
    key=lambda person: person[1]
)
```

Python uses the lambda expression to decide the sorting logic.

Common use cases:

- Sorting lists
- Filtering data
- Data transformation
- AI dataset processing

---

# 2️⃣ Dictionary Packing and Unpacking

Python allows functions to accept dynamic keyword arguments.

---

## 📦 Dictionary Packing (`**kwargs`)

When a function receives unknown keyword arguments, Python packs them into a dictionary.

Example:

```python
def user_info(**data):
    print(data)
```

Function call:

```python
user_info(
    name="Alice",
    age=30
)
```

Output:

```python
{
'name':'Alice',
'age':30
}
```

---

## 📤 Dictionary Unpacking (`**dictionary`)

A dictionary can be expanded into function arguments.

Example:

```python
server = {
    "ip":"127.0.0.1",
    "port":3306
}

connect(**server)
```

Python matches dictionary keys with function parameter names.

---

# 3️⃣ Variable Scope and Namespaces

Variable scope defines where a variable can be accessed.

Python mainly has two scopes:

---

# 🌍 Global Scope

Variables created outside functions.

Example:

```python
accuracy = 0.95

def show():
    print(accuracy)
```

Global variables can be accessed inside functions.

---

# 🔒 Local Scope

Variables created inside functions.

Example:

```python
def calculate():
    count = 10
```

`count` exists only inside the function.

Accessing it outside causes:

```
NameError
```

---

# 🌐 global Keyword

Normally, modifying a global variable inside a function creates a new local variable.

To modify the actual global variable:

```python
global variable_name
```

Example:

```python
accuracy = 0.85

def update():
    global accuracy
    accuracy = 0.90
```

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [lambda_functions.py](./lambda_functions.py) | Practice lambda expressions, anonymous functions, default values, and sorting using lambda. |
| 📄 [dict_pack_unpack.py](./dict_pack_unpack.py)| Learn dictionary packing using `**kwargs` and dictionary unpacking using `**dict`. |
| 📄 [variable_scope.py](./variable_scope.py)| Understand global variables, local variables, namespaces, and the `global` keyword. |

---

# 🎯 Outcome

By the end of Day-14, I can:

- ✅ Create simple lambda functions
- ✅ Use lambda with sorting operations
- ✅ Understand anonymous functions
- ✅ Pass dynamic data using `**kwargs`
- ✅ Expand dictionaries into function arguments
- ✅ Understand Python variable visibility
- ✅ Modify global variables safely using `global`

---

# 🚀 Key Takeaway

Lambda functions make Python code shorter and cleaner for simple operations.

Dictionary packing/unpacking makes functions flexible and powerful, especially when working with APIs and automation.

Understanding variable scope helps prevent bugs caused by unexpected variable changes and improves Python code organization.