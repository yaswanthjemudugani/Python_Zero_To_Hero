# 🐍 Day 04 - Python String Methods & String Operations

<img width="2752" height="1487" alt="image" src="https://github.com/user-attachments/assets/d0ab5532-b724-4c24-a095-d73b38ec7d44" />


## 📚 Overview

In Day 04, I learned how to work with **Python Strings** and explored different ways to manipulate, modify, and process text data.

Strings are one of the most frequently used data types in Python and are widely used in:

- 🤖 AI / LLM Applications
- 🌐 API Development
- 📄 File Processing
- 📊 Data Processing
- ⚙️ Automation Scripts
- 💻 Backend Development

---

# 🎯 Learning Objectives

By the end of this session, I learned:

- How to use Python built-in string methods
- How to modify and format string values
- How to search, replace, split, and join strings
- How string indexing works
- How to extract portions of strings using slicing
- Why strings are immutable in Python
- How to combine and repeat strings

---

# 📝 Concepts Covered

## 1️⃣ String Case Conversion Methods

Python provides built-in methods to change the letter casing of strings.

| Method | Description |
|---|---|
| `.upper()` | Converts all characters into uppercase |
| `.lower()` | Converts all characters into lowercase |
| `.capitalize()` | Converts only the first character into uppercase |
| `.title()` | Converts the first character of every word into uppercase |

### Example:

```python
text = "python programming"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())
```

Output:

```text
PYTHON PROGRAMMING
python programming
Python programming
Python Programming
```

---

# 2️⃣ String Cleaning Using strip()

The `.strip()` method removes unwanted characters from the beginning and end of a string.

By default, it removes:

- Spaces
- Tabs
- New line characters

Example:

```python
message = "   Hello Python   "

print(message.strip())
```

Output:

```text
Hello Python
```

### Removing Specific Characters

We can also provide characters to remove:

```python
response = "??Hello??"

print(response.strip("??"))
```

Output:

```text
Hello
```

---

# 3️⃣ Replacing String Values

## replace()

The `.replace()` method replaces an existing value with a new value.

Syntax:

```python
string.replace(old_value, new_value)
```

Example:

```python
text = "Python is powerful"

print(text.replace("Python", "AI"))
```

Output:

```text
AI is powerful
```

---

# 4️⃣ Counting String Occurrences

## count()

The `.count()` method returns the number of occurrences of a specific value.

Example:

```python
text = "AI is the future. AI is everywhere."

print(text.count("AI"))
```

Output:

```text
2
```

### Case-Insensitive Counting

Python string comparison is case-sensitive.

Example:

```python
text = "AI is the Future"

print(text.lower().count("future"))
```

Steps:

1. Convert text to lowercase
2. Count the required word

---

# 5️⃣ Splitting Strings

## split()

The `.split()` method converts a string into a list.

Example:

```python
sentence = "Python AI Machine Learning"

words = sentence.split(" ")

print(words)
```

Output:

```text
['Python', 'AI', 'Machine', 'Learning']
```

Common usage:

- Reading CSV data
- Processing text
- Extracting words

---

# 6️⃣ Joining Strings

## join()

The `.join()` method combines multiple strings from a list into a single string.

Example:

```python
languages = ["Python", "Java", "Go"]

result = " | ".join(languages)

print(result)
```

Output:

```text
Python | Java | Go
```

---

# 7️⃣ Removing Prefix and Suffix

## removeprefix()

Removes a specific value from the beginning of a string.

Example:

```python
url = "https://example.com"

print(url.removeprefix("https://"))
```

Output:

```text
example.com
```

---

## removesuffix()

Removes a specific value from the end of a string.

Example:

```python
filename = "report.pdf"

print(filename.removesuffix(".pdf"))
```

Output:

```text
report
```

---

# 🔒 String Immutability

## What is String Immutability?

Strings cannot be changed after creation.

Any string operation creates a **new string object** instead of modifying the original string.

Example:

```python
name = "Python"

name[0] = "J"
```

Output:

```text
TypeError
```

Correct approach:

```python
name = "J" + name[1:]
```

---

# 🔍 String Indexing

Python strings are ordered collections of characters.

Each character has an index position.

Example:

```python
message = "Python"
```

## Forward Indexing

Starts from `0`

| Character | P | y | t | h | o | n |
|-|-|-|-|-|-|-|
| Index | 0 | 1 | 2 | 3 | 4 | 5 |

Example:

```python
message[0]

Output:
P
```

---

## Negative Indexing

Starts from the end.

| Character | P | y | t | h | o | n |
|-|-|-|-|-|-|-|
| Index | -6 | -5 | -4 | -3 | -2 | -1 |

Example:

```python
message[-1]

Output:
n
```

---

# ✂️ String Slicing

String slicing extracts a portion of a string.

Syntax:

```python
string[start:stop:step]
```

| Parameter | Description |
|-|-|
| start | Starting index |
| stop | Ending position (not index) |
| step | Number of characters to skip |

---

## Examples

### Extract Characters

```python
text = "Python"

print(text[0:3])
```

Output:

```text
Pyt
```

---

### Using Step

```python
text[::2]
```

Output:

```text
Pto
```

---

### Reverse String

```python
text[::-1]
```

Output:

```text
nohtyP
```

---

# 📂 Files

| File | Description |
|-|-|
| 📄 [string_methods.py](./string_methods.py) | Practice examples covering Python built-in string methods |
| 📄 [string_operations.py](./string_operations.py) | Practice examples covering indexing, slicing, concatenation, and repetition |

---

# 🎯 Day 04 Outcome

After completing Day 04, I understand:

✅ Python built-in string methods  
✅ String formatting and cleaning  
✅ Searching and replacing text  
✅ Splitting and joining strings  
✅ Prefix and suffix handling  
✅ String immutability  
✅ Forward and negative indexing  
✅ String slicing techniques  
✅ Practical string manipulation skills  

---

# 🚀 Key Takeaway

String handling is a fundamental Python skill used in:

- 🤖 AI prompt processing
- 🌐 API responses
- 📄 File parsing
- 📊 Data transformation
- ⚙️ Automation workflows

A strong understanding of strings builds the foundation for advanced Python development.
