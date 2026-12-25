"""
=============================================================
Day 11 - Iteration using For Loops
=============================================================

Objective:
Learn how to repeat tasks using Python's for loop.

Topics Covered:
1. Introduction to Loops
2. Iterating Through Lists
3. Filtering Data
4. Case-Insensitive Search
5. Real-World Examples

Expected Outcome:
- Understand for loops.
- Iterate through collections.
- Filter data using conditions.
- Write cleaner and reusable programs.

=============================================================
"""

# ==========================================================
# What is a Loop?
# ==========================================================

"""
A loop allows us to execute the same block of code
multiple times.

Python provides two loop types:

1. for loop
2. while loop (covered later)

The for loop is used to iterate over collections such as:

✔ Lists
✔ Tuples
✔ Strings
✔ Dictionaries
✔ Sets
"""

print("========== Python For Loop ==========\n")


# ==========================================================
# Example 1: Iterating Through a List
# ==========================================================

"""
A for loop visits each element in the collection
one by one.
"""

print("========== Example 1 ==========")

numbers = [1, 2, 3, 4, 5]

for number in numbers:
    print(number)

print()


# ==========================================================
# Example 2: Filtering AI-Related Tweets
# ==========================================================

"""
Print only tweets related to AI or Machine Learning.
"""

print("========== Example 2 ==========")

tweets = [
    "Exploring AI applications",
    "Machine Learning is the future",
    "Having lunch with friends",
    "New advances in GenAI"
]

for tweet in tweets:

    if "AI" in tweet or "Machine Learning" in tweet:
        print(tweet)

print()


# ==========================================================
# Example 3: Case-Insensitive Search
# ==========================================================

"""
.lower() converts text to lowercase.

This allows searching without worrying
about uppercase or lowercase letters.
"""

print("========== Example 3 ==========")

feedback = [
    "Great Service!",
    "Excellent response time",
    "Had to wait too long",
    "EXCELLENT support from staff"
]

for comment in feedback:

    if "excellent" in comment.lower():
        print(comment)

print()


# ==========================================================
# Example 4: Temperature Monitoring
# ==========================================================

"""
Monitor temperature readings and alert
when the safe threshold is exceeded.
"""

print("========== Example 4 ==========")

temperature_readings = [71, 74, 78, 82, 85, 90]

threshold = 80

for temperature in temperature_readings:

    if temperature > threshold:
        print(f"⚠ Warning: {temperature}°F exceeds safe limit.")

print()


# ==========================================================
# Example 5: Server Monitoring
# ==========================================================

"""
Real-world DevOps example.

Check server CPU utilization.
"""

print("========== Example 5 ==========")

cpu_usage = [22, 35, 48, 77, 84, 93]

for cpu in cpu_usage:

    if cpu >= 80:
        print(f"🔴 High CPU Usage : {cpu}%")

    else:
        print(f"🟢 Normal CPU Usage : {cpu}%")

print()


# ==========================================================
# Example 6: AI Model Accuracy
# ==========================================================

"""
Display only models with accuracy above 90%.
"""

print("========== Example 6 ==========")

model_accuracy = {
    "GPT-4": 95,
    "Claude": 92,
    "Gemini": 89,
    "Llama": 87
}

for model, accuracy in model_accuracy.items():

    if accuracy >= 90:
        print(f"{model} -> {accuracy}%")

print()


# ==========================================================
# Example 7: Student Marks
# ==========================================================

"""
Print students who scored above 80.
"""

print("========== Example 7 ==========")

student_marks = [55, 72, 81, 95, 66, 89]

for mark in student_marks:

    if mark >= 80:
        print(f"Excellent Score : {mark}")

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ for loops iterate over collections.
✔ Lists are one of the most common collections.
✔ Conditions can filter required data.
✔ .lower() enables case-insensitive searches.
✔ Loops reduce repetitive code.
✔ Widely used in AI, automation, DevOps, APIs, and data processing.
"""

print("🎉 Day 11 - Iteration Practice Completed!")