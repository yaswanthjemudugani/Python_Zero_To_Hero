"""
==========================================================
Day-16 - CSV File Operations
==========================================================

Topics Covered:

- Reading CSV files
- Skipping CSV headers
- Processing CSV data
- Finding maximum values
- Writing CSV files
- Converting TXT files into CSV

==========================================================
"""

import csv


# ==========================================================
# 1. Reading CSV Files
# ==========================================================

"""
CSV (Comma-Separated Values)

Commonly used for:

- Reports
- Excel exports
- Logs
- Data processing
- Machine learning datasets
"""


Input_csv_file = "./config/model_logs.csv"

day_wise_tokens = {}


with open(Input_csv_file, mode="r") as file:

    csv_reader = csv.reader(file)

    # Skip CSV header row
    header = next(csv_reader)

    print("CSV Header:")
    print(header)


    for row in csv_reader:

        print(row)

        day = row[0]
        tokens = int(row[3])

        day_wise_tokens[day] = tokens


print("\nDay Wise Token Usage:")

print(day_wise_tokens)



# ==========================================================
# 2. Finding Maximum Token Usage
# ==========================================================

"""
max()

Finds the highest value from dictionary.

key=dict.get

Returns the key with the highest value.
"""


max_tokens_day = max(day_wise_tokens, key=day_wise_tokens.get)

print("\nMaximum Token Usage:")

print(max_tokens_day)

print(day_wise_tokens[max_tokens_day])



# ==========================================================
# 3. Writing CSV File
# ==========================================================

"""
csv.writer()

Used to create CSV files.

writerow()
-------------
Writes one row.

writerows()
-------------
Writes multiple rows.
"""


Model_Summary_Output = "./config/model_logs_summary.csv"


with open(Model_Summary_Output, mode="w", newline="") as file:

    writer = csv.writer(file)

    # Writing header
    writer.writerow(["Day", "Tokens Used"])


    # Writing data
    for day, tokens in day_wise_tokens.items():

        writer.writerow([day, tokens])


print("\nModel Summary CSV Created Successfully!")



# ==========================================================
# 4. Writing Multiple Rows using writerows()
# ==========================================================


Model_Performance_Output = "./config/model_performance.csv"


models = [

    ["gpt-3.5-turbo", 0.92, 150, 1200],

    ["gpt-4", 0.96, 300, 2500],

    ["gpt-4-turbo", 0.94, 200, 1800]

]


with open(Model_Performance_Output, mode="w", newline="") as file:

    writer = csv.writer(file)


    writer.writerow(
        [
            "Model",
            "Accuracy",
            "Response Time (ms)",
            "Tokens"
        ]
    )


    writer.writerows(models)


print("Model Performance CSV Created Successfully!")



# ==========================================================
# 5. Convert Text File into CSV File
# ==========================================================

"""
Example:

students.txt

101,John,Python
102,Alice,AI


Converted into:

students.csv
"""


INPUT_FILE = "./config/students.txt"

OUTPUT_FILE = "./config/students.csv"



with open(INPUT_FILE, mode="r") as txt_file:

    with open(OUTPUT_FILE, mode="w", newline="") as csv_file:

        writer = csv.writer(csv_file)


        for line in txt_file:

            row = line.strip().split(",")

            writer.writerow(row)



print("\nTXT to CSV Conversion Completed!")

print(f"Input File : {INPUT_FILE}")

print(f"Output File: {OUTPUT_FILE}")



# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

- csv.reader()
    Reads CSV files.

- next()
    Skips CSV header.

- csv.writer()
    Creates CSV files.

- writerow()
    Writes a single row.

- writerows()
    Writes multiple rows.

CSV is commonly used in:

- AI datasets
- Reports
- Logs
- Automation scripts
"""