# 🐍 Day-15 File Operations & CSV Handling

![img.png](img.png)

## 📚 Topics Covered

During **Day 15**, I learned the fundamentals of working with files in Python, including:

- 📂 Reading and writing text files
- ➕ Appending data to existing files
- 📄 File modes (`r`, `w`, `a`)
- 📍 Relative vs Absolute file paths
- 🔒 Using `with` statement for automatic file closing
- 📖 Reading partial file content using `read()`
- 📌 Using `tell()` and `seek()` for file navigation
- 📋 Reading files line-by-line using `splitlines()`
- 📊 Reading CSV files using the `csv` module
- ⏭️ Skipping CSV headers with `next()`
- 🔍 Processing CSV data using loops and dictionary comprehensions

---

## 📝 Concepts Practiced

### 📂 File Operations

- ✅ Opening files
- ✅ Reading complete and partial file content
- ✅ Writing new files
- ✅ Appending to existing files
- ✅ Closing files safely using `with`

---

### 📍 File Paths

Learned the difference between:

- 📂 Relative Paths (Recommended)
- 📍 Absolute Paths

---

### 📖 File Navigation

Practiced using:

- `read()`
- `read(n)`
- `tell()`
- `seek()`
- `splitlines()`

---

### 📊 CSV File Handling

Practiced:

- Importing the `csv` module
- Reading CSV files using `csv.reader()`
- Skipping the header using `next()`
- Iterating through rows
- Creating dictionaries using comprehensions
- Finding maximum values using `max()`

---

## 📂 Files

| File | Description |
|------|-------------|
| 📄 [file_operations.py](./file_operations.py) | Reading, writing, appending, file modes, `tell()`, `seek()`, `splitlines()`, and context managers. |
| 📄 [csv_file_operations.py](./csv_file_operations.py) | Reading CSV files, skipping headers, processing rows, dictionary comprehensions, and finding maximum values. |
| 📄 [configuration.txt](./config/configuration.txt) | Sample configuration file used for practicing text file operations. |
| 📄 [model_logs.csv](config/model_logs.csv) | Sample configuration file used for practicing csv file operations. |

---

## 🎯 Outcome

By the end of Day 15, I was able to:

- ✅ Read and write text files
- ✅ Append data without overwriting files
- ✅ Use relative paths for portable code
- ✅ Manage files safely using `with`
- ✅ Navigate file content with `tell()` and `seek()`
- ✅ Process CSV files using Python's `csv` module
- ✅ Extract and analyze data from CSV files
- ✅ Build a strong foundation for file handling and data processing in Python

---

## 💡 Best Practices

- ✔ Prefer **relative paths** over absolute paths.
- ✔ Always use **`with open()`** to automatically close files.
- ✔ Use **append (`a`)** mode to preserve existing data.
- ✔ Use **write (`w`)** mode carefully, as it overwrites existing content.
- ✔ Close files properly to avoid memory leaks.