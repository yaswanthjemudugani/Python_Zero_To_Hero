"""
=============================================================
Day 14 - Lambda Functions in Python
=============================================================

Objective:
Learn how to create and use anonymous functions using
the lambda keyword.

Topics Covered:

1. Normal Function vs Lambda Function
2. Lambda Syntax
3. Lambda with Multiple Arguments
4. Lambda with Default Arguments
5. Lambda with Sorting
6. Real-world Use Cases

=============================================================
"""


# ==========================================================
# 1. Normal Function Example
# ==========================================================

"""
A normal Python function is created using the def keyword.

Syntax:

def function_name(parameters):
    return expression
"""


def add_numbers(a, b, c):
    """Return the sum of three numbers."""

    return a + b + c


print("\n========== Normal Function ==========")

print(add_numbers(10, 20, 30))


# ==========================================================
# 2. Lambda Function Basics
# ==========================================================

"""
Lambda functions are anonymous functions.

Syntax:

lambda parameters: expression

Characteristics:

✔ No function name required
✔ No return keyword required
✔ Used for small one-line operations
"""


print("\n========== Lambda Function ==========")


result = (lambda a, b, c: a + b + c)(10, 20, 30)

print(result)


# ==========================================================
# 3. Assigning Lambda Function to a Variable
# ==========================================================

"""
A lambda function can be stored inside a variable.

The variable works like a normal function.
"""


print("\n========== Lambda Stored in Variable ==========")


square = lambda number: number ** 2


print(square(5))

print(square(10))


# ==========================================================
# 4. Lambda Function with Default Arguments
# ==========================================================

"""
Lambda functions can also have default values.

If no value is passed,
the default value will be used.
"""


print("\n========== Lambda Default Argument ==========")


calculate_power = lambda number=10: number ** 2


print(calculate_power())

print(calculate_power(20))


# ==========================================================
# 5. Lambda with Multiple Parameters
# ==========================================================

"""
Lambda functions can accept multiple parameters.

Example:

lambda x, y: x + y
"""


print("\n========== Multiple Parameters ==========")


multiply = lambda x, y: x * y


print(multiply(5, 10))

print(multiply(20, 3))


# ==========================================================
# 6. Lambda Function with Sorting
# ==========================================================

"""
The most common use of lambda functions is
with sorting operations.

The key parameter tells Python
how to sort the data.
"""


print("\n========== Sorting Using Lambda ==========")


friends = [
    ("Diana", 30),
    ("Ana", 25),
    ("Tudor", 22)
]


# Sort based on age

friends.sort(
    key=lambda person: person[1]
)


print("Sorted by age:")

print(friends)



# ==========================================================
# 7. Sorting Strings Using Lambda
# ==========================================================

"""
Lambda can also be used to sort strings
based on custom logic.
"""


print("\n========== Sorting By Name Length ==========")


names = [
    "Artificial Intelligence",
    "Python",
    "Machine Learning",
    "AI"
]


names.sort(
    key=lambda name: len(name)
)


print(names)


# ==========================================================
# 8. Lambda with List of Dictionaries
# ==========================================================

"""
Real-world example:

Sorting API or database data.

Example:
Sort users based on age.
"""


print("\n========== Sorting Dictionary Data ==========")


users = [
    {
        "name": "Alice",
        "age": 30
    },
    {
        "name": "Bob",
        "age": 25
    },
    {
        "name": "Charlie",
        "age": 35
    }
]


users.sort(
    key=lambda user: user["age"]
)


for user in users:
    print(user)


# ==========================================================
# 9. Lambda Returning Boolean Values
# ==========================================================

"""
Lambda functions can also return True/False.

Useful in filtering operations.
"""


print("\n========== Lambda Boolean Example ==========")


is_adult = lambda age: age >= 18


print(is_adult(25))

print(is_adult(15))


# ==========================================================
# 10. Lambda vs Normal Function Comparison
# ==========================================================

"""
Normal Function:

def add(a,b):
    return a+b


Lambda:

lambda a,b: a+b


Use normal functions when:
✔ Logic is complex
✔ Multiple statements are required
✔ Code needs documentation


Use lambda when:
✔ Logic is simple
✔ Only one expression is required
✔ Temporary operation is needed
"""


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Lambda functions are anonymous functions.

✔ Syntax:

    lambda arguments: expression


✔ Lambda functions do not require return.

✔ They are useful for short operations.

✔ Lambda is commonly used with:
    - sort()
    - map()
    - filter()


✔ Lambda functions improve readability
  when the logic is simple.

✔ For complex logic, normal functions
  using def are recommended.
"""


print("\n🎉 Day 14 - Lambda Functions Completed!")