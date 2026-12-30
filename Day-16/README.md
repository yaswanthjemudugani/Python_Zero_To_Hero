# 🐍 Day-16 CSV & JSON File Operations

![img.png](img.png)

---

# 📚 Overview

During **Day-16**, I learned how to work with structured data formats using Python.

The main focus was:

- 📊 Advanced CSV file handling
- 📝 Writing CSV reports
- 🔄 Converting text files into CSV format
- 📦 Reading JSON configuration files
- 🌐 Processing JSON data from APIs
---

# 📚 Topics Covered

---

# 1️⃣ CSV File Operations

CSV (**Comma-Separated Values**) is a common format used to store tabular data.

Examples:

- Excel exports
- Reports
- Logs
- Machine learning datasets
- Application data

Python provides the built-in:

```python
import csv
```

module to work with CSV files.

---

## 📖 Reading CSV Files

Using:

```python
csv.reader()
```

we can read CSV rows one by one.

Example:

```python
with open("file.csv") as file:

    reader = csv.reader(file)

```

---

## ⏭️ Skipping CSV Headers

The first row usually contains column names.

Using:

```python
next(csv_reader)
```

we can skip the header row.

Example:

```text
Day,Model,Tokens

2026-01-01,GPT-4,3500
```

---

## 🔍 Processing CSV Data

Practiced:

- Looping through rows
- Extracting columns
- Converting values
- Creating dictionaries

Example:

```python
{
"Day-1":3500,
"Day-2":4200
}
```

---

# 2️⃣ Writing Data to CSV

Python can create CSV reports using:

```python
csv.writer()
```

Example use cases:

- Generating reports
- Exporting logs
- Saving processed data

Practiced:

- Writing headers
- Writing individual rows
- Writing multiple rows using:

```python
writerows()
```

---

# 3️⃣ Text File to CSV Conversion

Learned how to convert:

```
students.txt
```

into:

```
students.csv
```

Process:

1. Read text file
2. Split data using commas
3. Write rows into CSV format

Common real-world uses:

- Data migration
- Log conversion
- Report generation

---

# 4️⃣ JSON File Operations

JSON (**JavaScript Object Notation**) is widely used for:

- API responses
- Configuration files
- Application settings

Python provides:

```python
import json
```

module.

---

## 📖 Reading JSON Files

Using:

```python
json.load()
```

we can convert JSON data into Python objects.

Example:

JSON:

```json
{
"name":"AI Agent"
}
```

Python:

```python
{
"name":"AI Agent"
}
```

---

# 5️⃣ Accessing Nested JSON Data

Practiced accessing values inside nested structures.

Example:

```python
config["default_parameters"]["temperature"]
```

Used for:

- AI model configuration
- Application settings
- Environment configuration

---

# 6️⃣ Parsing JSON API Responses

Learned how to process API responses using:

```python
requests
```

Example flow:

```
API Request
     |
     ↓
JSON Response
     |
     ↓
Python Dictionary/List
```

---

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 2xx | Successful response |
| 3xx | Redirection |
| 4xx | Client error |
| 5xx | Server error |

---

# 📂 Files

| File | Description |
|------|-------------|
| 📄 [csv_file_operations.py](./csv_file_operations.py) | Reading CSV files, writing CSV reports, and converting text files into CSV format. |
| 📁 [config/model_logs.csv](./config/model_logs.csv)| Sample CSV data used for practicing CSV operations. |
| 📁 [config/students.txt](./config/students.txt)| Input text file converted into CSV format. |
| 📄 [json_file_operations.py](./json_file_operations.py)| Reading JSON files, accessing nested data, and processing API JSON responses. |
| 📁 [config/sample.json](./config/sample.json)| Sample JSON configuration file. |

---

# 🎯 Outcome

By the end of Day-16, I can:

- ✅ Process structured CSV data
- ✅ Generate CSV reports automatically
- ✅ Convert text data into CSV format
- ✅ Read JSON configuration files
- ✅ Extract nested JSON values
- ✅ Handle API JSON responses
- ✅ Understand data formats used in real-world applications

---

# 💡 Key Takeaways

✔ CSV is commonly used for tabular data.

✔ JSON is the standard format for APIs and configurations.

✔ Python dictionaries and JSON objects are closely related.
