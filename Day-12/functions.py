"""
=============================================================
Day 12 - Python Functions
=============================================================

Objective:
Learn how to create reusable blocks of code using
Python functions.

Topics Covered:
1. What is a Function?
2. Creating Functions
3. Calling Functions
4. Function Reusability
5. Docstrings
6. help() Function
7. Built-in Functions
8. Real-World Examples

Expected Outcome:
- Understand why functions are used.
- Create your own functions.
- Call functions multiple times.
- Write documentation using docstrings.

=============================================================
"""

# ==========================================================
# What is a Function?
# ==========================================================

"""
A function is a reusable block of code that performs
a specific task.

Instead of writing the same code multiple times,
we write it once inside a function and call it
whenever we need it.

Advantages of Functions:

✔ Reduce code duplication
✔ Improve readability
✔ Easy to maintain
✔ Reusable
✔ Modular programming
"""

print("========== Python Functions ==========\n")


# ==========================================================
# Example 1 : Creating Your First Function
# ==========================================================

"""
Functions are created using the 'def' keyword.

Syntax:

def function_name():
    statements
"""

print("========== Example 1 ==========")


def hello_world():
    """Prints a welcome message."""

    company = "RNSTECH"

    print(f"Welcome to {company}")
    print("Thank You!\n")


# Calling the function
hello_world()

print("Program continues...\n")


# ==========================================================
# Example 2 : Calling a Function Multiple Times
# ==========================================================

"""
One of the biggest advantages of functions
is code reusability.

Write once.
Use many times.
"""

print("========== Example 2 ==========")

hello_world()

print("Learning Python...\n")

hello_world()

print("Learning AI...\n")

hello_world()

print("Learning Automation...\n")


# ==========================================================
# Example 3 : Another Simple Function
# ==========================================================

print("========== Example 3 ==========")


def welcome_message():
    """Displays a welcome message."""

    print("Welcome to Python Functions!")

    number = 10

    print(f"Stored Number : {number}")


welcome_message()

print()


# ==========================================================
# Example 4 : Docstrings
# ==========================================================

"""
Docstrings explain what a function does.

They are written using triple double quotes.

Python can display them using help().
"""

print("========== Example 4 ==========")


def say_hello():
    """
    Prints a greeting message.

    This function demonstrates
    how docstrings work.
    """

    print("Hello!")


say_hello()

print()


# ==========================================================
# Example 5 : Using help()
# ==========================================================

"""
The help() function displays
the documentation of a function.

Uncomment the next line to see
the documentation.

help(say_hello)
"""

print("========== Example 5 ==========")


help(say_hello)



# ==========================================================
# Example 6 : Built-in Functions
# ==========================================================

"""
Python already provides many built-in functions.

Examples:

len()
type()
print()
input()
sum()
max()
min()
"""

print("========== Example 6 ==========")

numbers = [10, 20, 30, 40, 50]

print(f"Length : {len(numbers)}")

print(f"Maximum : {max(numbers)}")

print(f"Minimum : {min(numbers)}")

print(f"Sum : {sum(numbers)}")

print()


# ==========================================================
# Example 7 : Function for Greeting
# ==========================================================

"""
A simple reusable function.

Notice that we call it
multiple times.
"""

print("========== Example 7 ==========")


def greet():
    """Prints a greeting."""

    print("Hello Python Learner!")


greet()
greet()
greet()

print()


# ==========================================================
# Example 8 : Real-World Example (Server Health)
# ==========================================================

"""
Imagine checking a server's health.

Instead of writing the same print
statement repeatedly,
we create a function.
"""

print("========== Example 8 ==========")


def check_server():
    """Displays server status."""

    print("Server Status : Healthy ✅")


check_server()
check_server()
check_server()

print()


# ==========================================================
# Example 9 : AI Model Status
# ==========================================================

"""
Reusable function for displaying
AI model status.
"""

print("========== Example 9 ==========")


def model_status():
    """Displays model information."""

    print("GPT-4 Model Loaded Successfully.")


model_status()
model_status()

print()


# ==========================================================
# Example 10 : Daily Backup Example
# ==========================================================

"""
A DevOps example.

Imagine a backup task
that runs every day.
"""

print("========== Example 10 ==========")


def backup_completed():
    """Displays backup completion message."""

    print("Daily Backup Completed Successfully.")


backup_completed()
backup_completed()

print()


# ==========================================================
# Example 11 : Function vs Repeated Code
# ==========================================================

"""
Without Functions:

print("Welcome")
print("Welcome")
print("Welcome")

With Functions:

def welcome():
    print("Welcome")

welcome()
welcome()
welcome()

Functions make programs cleaner
and easier to maintain.
"""

print("========== Example 11 ==========")


def welcome():
    """Displays a welcome message."""

    print("Welcome!")


welcome()
welcome()
welcome()

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Functions are reusable blocks of code.
✔ Functions are created using 'def'.
✔ A function executes only when called.
✔ Functions improve readability.
✔ Functions reduce code duplication.
✔ Docstrings explain what a function does.
✔ help() displays function documentation.
✔ Python provides many built-in functions.
✔ Functions are widely used in automation,
  APIs, AI, web development, DevOps,
  and almost every Python project.
"""

print("🎉 Day 12 - Python Functions Practice Completed!")