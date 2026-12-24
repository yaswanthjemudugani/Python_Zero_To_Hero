"""
=============================================================
Day 10 - Logical Operators in Python
=============================================================

Objective:
Learn how to combine multiple conditions using logical
operators. Logical operators are widely used in decision-
making, validations, authentication, and real-world
applications.

Topics Covered:
1. AND Operator
2. OR Operator
3. NOT Operator
4. Combining Multiple Conditions
5. Real-World Examples

Expected Outcome:
- Understand logical operators.
- Combine multiple conditions.
- Write better decision-making programs.
- Learn how Python evaluates conditions.

=============================================================
"""

# ==========================================================
# What are Logical Operators?
# ==========================================================

"""
Logical operators combine two or more conditions.

Python provides three logical operators:

1. and
2. or
3. not
"""

print("========== Logical Operators ==========\n")

# ==========================================================
# AND Operator
# ==========================================================

"""
The AND operator returns True only if BOTH conditions are True.

Truth Table

Condition 1    Condition 2      Result
---------------------------------------
True           True             True
True           False            False
False          True             False
False          False            False
"""

print("========== AND Operator ==========")

age = 16
has_student_id = True

if age < 18 and has_student_id:
    print("✅ Student discount applied.")

else:
    print("❌ Student discount not available.")

print()

# ==========================================================
# OR Operator
# ==========================================================

"""
The OR operator returns True if AT LEAST ONE condition is True.

Truth Table

Condition 1    Condition 2      Result
---------------------------------------
True           True             True
True           False            True
False          True             True
False          False            False
"""

print("========== OR Operator ==========")

first_time_user = False
has_promo_code = True

if first_time_user or has_promo_code:
    print("🎉 Discount applied!")

else:
    print("No discount available.")

print()

# ==========================================================
# NOT Operator
# ==========================================================

"""
The NOT operator reverses a Boolean value.

not True  -> False
not False -> True
"""

print("========== NOT Operator ==========")

profile_completed = True

if not profile_completed:
    print("Please complete your profile.")

else:
    print("✅ Your profile is complete.")

print()

# ==========================================================
# Combining Multiple Logical Operators
# ==========================================================

"""
Logical operators can be combined to create
more advanced conditions.
"""

print("========== Combined Conditions ==========")

age = 16
has_parental_consent = False

if not (age >= 18 or has_parental_consent):
    print("❌ Registration denied.")

else:
    print("✅ Registration approved.")

print()

# ==========================================================
# Example: Weather Check
# ==========================================================

"""
Example:

Go to the beach only if:

✔ Temperature is greater than 25°C
AND
✔ It is sunny
"""

print("========== Weather Example ==========")

temperature = 15
is_sunny = False

if temperature > 25 and is_sunny:
    print("🏖️ Perfect day for the beach!")

else:
    print("🌥️ Maybe another day.")

print()

# ==========================================================
# Example: Contact Information
# ==========================================================

"""
The user must provide either:

✔ Email
OR
✔ Phone Number
"""

print("========== Contact Validation ==========")

email = "user@example.com"
phone_number = ""

if email or phone_number:
    print("✅ Contact information received.")

else:
    print("❌ Please provide an email or phone number.")

print()

# ==========================================================
# Example: Login Validation
# ==========================================================

"""
A user can log in only if:

✔ Username is provided
AND
✔ Password is provided
"""

print("========== Login Validation ==========")

username = "admin"
password = "password123"

if username and password:
    print("✅ Login successful.")

else:
    print("❌ Username or password missing.")

print()

# ==========================================================
# Example: AI Model Deployment
# ==========================================================

"""
Imagine an AI model should be deployed only when:

✔ Accuracy is greater than or equal to 90%
AND
✔ Model testing has passed.
"""

print("========== AI Deployment ==========")

accuracy = 94
testing_passed = True

if accuracy >= 90 and testing_passed:
    print("🚀 AI model is ready for deployment.")

else:
    print("⚠️ Model needs more testing.")

print()

# ==========================================================
# Example: Server Health Check
# ==========================================================

"""
Deploy only if:

✔ CPU usage is below 80%
AND
✔ Memory usage is below 80%
"""

print("========== Server Health Check ==========")

cpu_usage = 55
memory_usage = 70

if cpu_usage < 80 and memory_usage < 80:
    print("✅ Server is healthy.")

else:
    print("⚠️ Server resources are high.")

print()

# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ and returns True only if all conditions are True.
✔ or returns True if at least one condition is True.
✔ not reverses a Boolean value.
✔ Logical operators are widely used in decision-making.
✔ Parentheses improve readability when combining conditions.
✔ Used in authentication, APIs, AI, automation, and validations.
"""

print("🎉 Day 10 - Logical Operators Practice Completed!")