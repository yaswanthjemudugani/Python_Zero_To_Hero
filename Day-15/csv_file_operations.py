"""
=============================================================
Day 15 - CSV File Operations in Python
=============================================================

Objective:
Learn how to read and process CSV (Comma-Separated Values)
files using Python's built-in csv module.

Topics Covered:

1. Importing the csv module
2. Reading CSV files
3. Skipping the header row
4. Iterating through CSV records
5. Creating dictionaries from CSV data
6. Finding the maximum value

=============================================================
"""

# Import Python's built-in csv module
import csv


# ==========================================================
# 1. Reading a CSV File
# ==========================================================

"""
CSV (Comma-Separated Values) files are commonly used for:

- Reports
- Excel exports
- Machine Learning datasets
- API data
- Logs

Example:

Date,Model,Requests,Tokens
2026-01-01,GPT-4,20,3500
"""

print("\n========== Reading CSV File ==========")

with open("./config/model_logs.csv", mode="r", newline="", encoding="utf-8") as file:

    csv_reader = csv.reader(file)

    # Read the first row (header)
    header = next(csv_reader)

    print("Header:")
    print(header)

    print("\nRows:")

    for row in csv_reader:
        print(row)


# ==========================================================
# 2. Reading CSV Again for Processing
# ==========================================================

"""
Once a csv_reader reaches the end of the file,
it cannot be reused.

So we open the file again.
"""

print("\n========== Creating Dictionary ==========")

day_wise_tokens = {}

with open("./config/model_logs.csv", mode="r", newline="", encoding="utf-8") as file:

    csv_reader = csv.reader(file)

    # Skip header
    next(csv_reader)

    for row in csv_reader:

        day = row[0]
        tokens = int(row[3])

        day_wise_tokens[day] = tokens

print(day_wise_tokens)


# ==========================================================
# 3. Dictionary Comprehension
# ==========================================================

"""
The same dictionary can be created
using dictionary comprehension.
"""

print("\n========== Dictionary Comprehension ==========")

with open("./config/model_logs.csv", mode="r", newline="", encoding="utf-8") as file:

    csv_reader = csv.reader(file)

    next(csv_reader)

    token_usage = {

        row[0]: int(row[3])

        for row in csv_reader

    }

print(token_usage)


# ==========================================================
# 4. Finding Maximum Token Usage
# ==========================================================

"""
max(dictionary, key=dictionary.get)

Returns the key having the largest value.
"""

print("\n========== Maximum Token Usage ==========")

highest_day = max(

    token_usage,

    key=token_usage.get

)

print(f"Highest Token Usage Day : {highest_day}")

print(f"Tokens Used            : {token_usage[highest_day]}")


# ==========================================================
# 5. Reading CSV Using a for Loop
# ==========================================================

"""
Loop through every row and display
formatted output.
"""

print("\n========== Formatted Output ==========")

with open("./config/model_logs.csv", mode="r", newline="", encoding="utf-8") as file:

    csv_reader = csv.reader(file)

    next(csv_reader)

    for row in csv_reader:

        day = row[0]
        model = row[1]
        requests = row[2]
        tokens = row[3]

        print(

            f"Date: {day} | "
            f"Model: {model} | "
            f"Requests: {requests} | "
            f"Tokens: {tokens}"

        )


# ==========================================================
# Summary
# ==========================================================

"""
Key Points

✔ Import csv module before working with CSV files.

✔ csv.reader() reads CSV data.

✔ next(csv_reader) skips the header row.

✔ Each row is returned as a list.

✔ Dictionary comprehensions make code concise.

✔ max() can find the largest value in a dictionary.

✔ CSV files are widely used in:

    - AI datasets
    - Excel reports
    - APIs
    - DevOps logs
    - Data analytics

"""

print("\n🎉 Day 15 - CSV File Operations Completed!")