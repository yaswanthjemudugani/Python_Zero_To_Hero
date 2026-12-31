"""
==========================================================
Day-17 - Exception Handling in Python
==========================================================

Topics Covered:

- Syntax Errors
- Runtime Errors
- try
- except
- else
- finally

==========================================================
"""


# ==========================================================
# Syntax Errors vs Runtime Errors
# ==========================================================

"""
Syntax Errors:
--------------
Errors found before the program starts.

Examples:
- Missing colon (:)
- Incorrect indentation
- Misspelled keywords

Runtime Errors:
---------------
Errors that occur while the program is running.

Examples:
- ZeroDivisionError
- FileNotFoundError
- TypeError
- ValueError
"""


# ==========================================================
# Execution Flow
# ==========================================================

"""
Execution Flow:

1. Execute the try block.

2. If an exception occurs:
      -> Execute the matching except block.
      -> Skip the else block.

3. If no exception occurs:
      -> Execute the else block.

4. The finally block always executes.
"""


# ==========================================================
# Example Function
# ==========================================================

def print_numbers():
    """Print numbers from 0 to 9."""

    for number in range(10):
        print(number)


print("Printing Numbers:")

print_numbers()


# ==========================================================
# Exception Handling Example
# ==========================================================

print("\n========== Exception Handling ==========")

try:

    # Read a file
    with open("sample_file.txt", "r") as file:
        content = file.read()
        print(content)

    # Division
    a = 10
    b = 2

    result = a / b

    print(f"Division Result: {result}")

    # Uncomment to test another exception
    # print(xyz)

except FileNotFoundError as error:

    print(f"File Not Found : {error}")

except ZeroDivisionError as error:

    print(f"Division Error : {error}")

except Exception as error:

    print(f"Unexpected Error : {error}")

else:

    print("\nProgram executed successfully.")

finally:

    print("Finally block always executes.")

    # Verify whether the file is closed
    if file.closed:
        print("File has been closed properly.")
    else:
        print("Closing the file...")
        file.close()

    print("End of Program.")


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

- try
    Contains code that may raise an exception.

- except
    Handles specific exceptions.

- else
    Executes only when no exception occurs.

- finally
    Always executes, regardless of success or failure.

Best Practices:

- Catch specific exceptions before generic exceptions.
- Keep only risky code inside the try block.
- Use finally for cleanup tasks.
"""


print("\n🎉 Day 17 - Exception Handling Completed!")
print("🏆 Congratulations! You have successfully completed Python Fundamentals.")