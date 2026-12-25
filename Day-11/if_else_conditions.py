"""
=============================================================
Day 11 - Conditional Statements (if, elif, else)
=============================================================

Objective:
Learn how to make decisions in Python using if, elif,
and else statements.

Topics Covered:
1. if Statement
2. if...else Statement
3. if...elif...else Statement
4. Nested if Statements
5. User Input with Conditions
6. Real-World Examples

Expected Outcome:
- Understand decision making in Python.
- Learn nested conditions.
- Practice multiple conditional branches.
- Build simple real-world programs.

=============================================================
"""

# ==========================================================
# What are Conditional Statements?
# ==========================================================

"""
Conditional statements allow a program to make decisions.

Python provides three keywords:

1. if
2. elif
3. else

Syntax:

if condition:
    statements

elif another_condition:
    statements

else:
    statements

NOTE:
Python uses INDENTATION (spaces) to identify
which statements belong to each condition.
"""

print("========== Conditional Statements ==========\n")


# ==========================================================
# Example 1: Simple if Statement
# ==========================================================

"""
The code inside the if block executes only if
the condition evaluates to True.
"""

print("========== Example 1 ==========")

age = 20

if age >= 18:
    print("You are eligible to vote.")

print("Program continues...\n")


# ==========================================================
# Example 2: if...else Statement
# ==========================================================

"""
Use else when there are only two possible outcomes.
"""

print("========== Example 2 ==========")

marks = 35

if marks >= 40:
    print(f"Student Passed with {marks} marks.")

else:
    print(f"Student Failed with {marks} marks.")

print()


# ==========================================================
# Example 3: if...elif...else Statement
# ==========================================================

"""
Use elif when multiple conditions need to be checked.

Python checks conditions from top to bottom.

The first matching condition executes,
and the remaining conditions are skipped.
"""

print("========== Example 3 ==========")

student_mark = 82

if student_mark >= 90:
    print("Grade A - Outstanding")

elif student_mark >= 80:
    print("Grade B - Excellent")

elif student_mark >= 70:
    print("Grade C - Good")

elif student_mark >= 60:
    print("Grade D - Average")

elif student_mark >= 40:
    print("Grade E - Pass")

else:
    print("Failed")

print()


# ==========================================================
# Example 4: Nested if Statement
# ==========================================================

"""
An if statement inside another if statement
is called a Nested if.

Useful when one condition depends on another.
"""

print("========== Example 4 ==========")

student_mark = 95

if student_mark >= 40:

    print(f"Student Passed ({student_mark})")

    if student_mark >= 90:
        print("🏆 Grade A - Outstanding")

    elif student_mark >= 80:
        print("🥇 Grade B - Excellent")

    elif student_mark >= 70:
        print("🥈 Grade C - Good")

    elif student_mark >= 60:
        print("🥉 Grade D - Average")

    else:
        print("Grade E - Pass")

else:
    print("Student Failed")

print()


# ==========================================================
# Example 5: Temperature Checker (User Input)
# ==========================================================

"""
Take temperature from the user and display
an appropriate weather message.
"""

print("========== Example 5 ==========")

temperature = int(input("Enter temperature in Celsius: "))

if temperature < 0:
    print("❄️ It's freezing. Wear a heavy coat.")

elif temperature < 15:
    print("🧥 It's chilly. Wear a jacket.")

elif temperature < 25:
    print("🙂 Pleasant weather.")

else:
    print("☀️ It's hot. Stay hydrated.")

print("Program continues after the if block.\n")


# ==========================================================
# Example 6: Static Temperature Example
# ==========================================================

"""
Using a fixed value instead of user input.
"""

print("========== Example 6 ==========")

temperature = 10

if temperature < 15:
    print("🧥 It's chilly!")

elif temperature < 27:
    print("🙂 Weather is pleasant.")

else:
    print("☀️ It's hot outside.")

print()


# ==========================================================
# Example 7: Login Validation
# ==========================================================

"""
Real-world Example:

Check whether the entered username
matches the expected username.
"""

print("========== Example 7 ==========")

username = "admin"

if username == "admin":
    print("✅ Login Successful")

else:
    print("❌ Invalid Username")

print()


# ==========================================================
# Example 8: AI Model Accuracy
# ==========================================================

"""
A simple example showing how AI models
can be evaluated using conditions.
"""

print("========== Example 8 ==========")

accuracy = 94

if accuracy >= 95:
    print("Excellent Model")

elif accuracy >= 90:
    print("Very Good Model")

elif accuracy >= 80:
    print("Good Model")

else:
    print("Needs Improvement")

print()


# ==========================================================
# Example 9: Server Health Status
# ==========================================================

"""
DevOps Example

Determine server health based on CPU usage.
"""

print("========== Example 9 ==========")

cpu_usage = 72

if cpu_usage < 50:
    print("🟢 Server Health: Excellent")

elif cpu_usage < 80:
    print("🟡 Server Health: Normal")

else:
    print("🔴 High CPU Usage")

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ if executes when the condition is True.
✔ else executes when all conditions are False.
✔ elif checks multiple conditions.
✔ Python executes only the first matching condition.
✔ Indentation defines code blocks.
✔ Nested if statements allow complex decision making.
✔ Conditional statements are widely used in AI,
  APIs, automation, web development, and DevOps.
"""

print("🎉 Day 11 - Conditional Statements Practice Completed!")