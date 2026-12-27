"""
=============================================================
Day 13 - Return Statements in Python
=============================================================

Objective:
Learn how to return values from functions, return multiple
values, unpack returned values, and understand how the
return statement controls function execution.

Topics Covered:
1. Built-in Functions with Return Values
2. Returning a Single Value
3. Returning Multiple Values
4. Tuple Packing & Unpacking
5. return Statement
6. pass Statement

=============================================================
"""


# ==========================================================
# 1. Built-in Functions That Return Values
# ==========================================================

"""
Many Python built-in functions return values.

Example:
len() returns the number of characters
inside a string.
"""

print("\n========== Built-in Function ==========")

name = "RNS Tech"

length = len(name)

print("Name   :", name)
print("Length :", length)


# ==========================================================
# 2. Returning a Single Value
# ==========================================================

"""
The return keyword sends a value
back to the caller.

Syntax:

return value
"""

print("\n========== Returning One Value ==========")


def add(a, b):
    """Return the sum of two numbers."""

    return a + b


result = add(5, 10)

print("5 + 10 =", result)

print("20 + 30 =", add(20, 30))

print("100 + 200 =", add(100, 200))


# ==========================================================
# 3. return Stops Function Execution
# ==========================================================

"""
Once Python executes the return statement,
the function immediately ends.

Any code written after return
will never execute.
"""

print("\n========== return Stops Execution ==========")


def example_function():

    return "This value is returned."

    # This line will never execute.
    print("You will never see this message.")


message = example_function()

print(message)


# ==========================================================
# 4. Function Without a Return Statement
# ==========================================================

"""
If a function does not contain
a return statement,

Python automatically returns None.
"""

print("\n========== No Return ==========")


def welcome():

    print("Welcome to Python!")


output = welcome()

print("Returned Value :", output)


# ==========================================================
# 5. Using pass
# ==========================================================

"""
pass is used as a placeholder.

Useful while developing
functions that will be
implemented later.
"""

print("\n========== pass Statement ==========")


def future_feature():
    """Feature coming soon."""

    pass


print("Function created successfully.")


# ==========================================================
# 6. Returning Multiple Values
# ==========================================================

"""
Python allows returning multiple values.

Internally,
Python packs these values
into a tuple.
"""

print("\n========== Multiple Return Values ==========")


def calculate(number):
    """
    Return:

    Number
    Square
    Cube
    Fourth Power
    """

    return (
        number,
        number ** 2,
        number ** 3,
        number ** 4
    )


result = calculate(5)

print(result)

print(type(result))


# ==========================================================
# 7. Tuple Unpacking
# ==========================================================

"""
Returned tuple values can be
stored into multiple variables.
"""

print("\n========== Tuple Unpacking ==========")

number, square, cube, fourth_power = calculate(10)

print("Number       :", number)
print("Square       :", square)
print("Cube         :", cube)
print("Fourth Power :", fourth_power)


# ==========================================================
# 8. Real-World Example
# ==========================================================

"""
Imagine calculating a student's result.

Instead of returning one value,
return multiple useful values.
"""

print("\n========== Student Result ==========")


def student_result(marks):

    total = sum(marks)

    average = total / len(marks)

    highest = max(marks)

    lowest = min(marks)

    return total, average, highest, lowest


marks = [80, 90, 70, 95, 88]

total, average, highest, lowest = student_result(marks)

print("Total    :", total)

print("Average  :", average)

print("Highest  :", highest)

print("Lowest   :", lowest)


# ==========================================================
# 9. Returning Boolean Values
# ==========================================================

"""
Functions often return True or False.

This is common in validation,
authentication, and automation.
"""

print("\n========== Boolean Return ==========")


def is_adult(age):

    return age >= 18


print(is_adult(25))

print(is_adult(12))


# ==========================================================
# 10. Returning Strings
# ==========================================================

"""
Functions can also return strings.
"""

print("\n========== Returning Strings ==========")


def greet(name):

    return f"Welcome, {name}!"


message = greet("Yaswanth")

print(message)


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ return sends a value back to the caller.

✔ Once return executes,
  the function immediately stops.

✔ Code written after return
  never executes.

✔ A function without return
  automatically returns None.

✔ Multiple values are packed
  into a tuple.

✔ Tuple unpacking stores returned
  values into separate variables.

✔ pass is a placeholder used
  while building functions.

✔ Functions commonly return
  numbers, strings, tuples,
  lists, dictionaries, and
  boolean values.
"""

print("\n🎉 Day 13 - Return Statements Completed!")