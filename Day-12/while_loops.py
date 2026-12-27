"""
=============================================================
Day 12 - While Loops & Loop Control Statements
=============================================================

Objective:
Learn how to repeat code using while loops and control
the flow of execution using continue, break, and pass.

Topics Covered:
1. While Loops
2. Infinite Loops
3. continue
4. break
5. pass
6. while...else
7. Nested Loops

Expected Outcome:
- Understand while loops.
- Prevent infinite loops.
- Control loop execution.
- Write cleaner and efficient programs.

=============================================================
"""

# ==========================================================
# What is a While Loop?
# ==========================================================

"""
A while loop repeatedly executes a block of code
as long as the given condition is True.

Syntax:

while condition:
    statements

Important:

A while loop usually needs three things:

1. Starting Value
2. Condition
3. Increment or Decrement

Without updating the variable,
the loop may run forever (Infinite Loop).
"""

print("========== While Loop ==========\n")


# ==========================================================
# Example 1 : Simple While Loop
# ==========================================================

"""
Increase the temperature until it reaches 80°F.
"""

print("========== Example 1 ==========")

temperature = 70        # Starting Value

while temperature < 80:  # Condition

    print(f"Current Temperature : {temperature}°F")

    temperature += 2      # Increment

print("Heating completed.\n")


# ==========================================================
# Example 2 : continue Statement
# ==========================================================

"""
continue skips the remaining code
of the current iteration and moves
to the next iteration.

Here we ignore common words.
"""

print("========== Example 2 ==========")

sentence = "AI is the future of technology."

print("Words in Sentence:")
print(sentence.split())

print()

for word in sentence.split():

    # Ignore common words
    if word.lower() in ["is", "the", "of"]:
        continue

    print(f"Important Word : {word}")

print()


# ==========================================================
# Example 3 : Infinite Loop with break
# ==========================================================

"""
while True creates an infinite loop.

It keeps asking the user until
valid input is provided.

break exits the loop immediately.
"""

print("========== Example 3 ==========")

while True:

    prompt = input("Enter an AI prompt: ")

    if len(prompt) < 5:
        print("❌ Prompt too short.")
        print()
        continue

    print(f"Generating response for: {prompt}")

    break

print("Exited the loop successfully.\n")


# ==========================================================
# Example 4 : pass Statement
# ==========================================================

"""
pass does absolutely nothing.

It is used as a placeholder while
writing programs.
"""

print("========== Example 4 ==========")

for model in range(5):
    pass

print("Loop executed successfully using pass.\n")


# ==========================================================
# Example 5 : break Statement
# ==========================================================

"""
Stop searching once the required
keyword is found.
"""

print("========== Example 5 ==========")

keywords = [
    "innovation",
    "deep learning",
    "AI revolution",
    "neural networks",
    "machine learning"
]

for keyword in keywords:

    print(f"Checking : {keyword}")

    if keyword == "AI revolution":
        print("✅ Urgent keyword found.")
        print("Stopping search...\n")
        break

print()


# ==========================================================
# Example 6 : while...else
# ==========================================================

"""
The else block executes ONLY if
the while loop finishes normally.

If break executes,
the else block is skipped.
"""

print("========== Example 6 ==========")

temperature = 70

while temperature < 80:

    print(f"Temperature : {temperature}°F")

    if temperature == 75:
        print("Threshold reached.")
        print("Monitoring stopped.\n")
        #break

    temperature += 1

else:
    print("Monitoring completed successfully.")

print()


# ==========================================================
# Example 7 : Nested Loops
# ==========================================================

"""
A loop inside another loop
is called a Nested Loop.

break exits ONLY the inner loop.
"""

print("========== Example 7 ==========")

for i in range(3):

    for j in range(3):

        if j == 1:
            break

    print(f"i = {i}, j = {j}")

print()


# ==========================================================
# Example 8 : Login Validation (Real-World Example)
# ==========================================================

"""
Keep asking the user until
the correct password is entered.
"""

print("========== Example 8 ==========")

correct_password = "python123"

while True:

    password = input("Enter Password: ")

    if password == correct_password:
        print("✅ Login Successful\n")
        break

    print("❌ Incorrect Password. Try Again.\n")


# ==========================================================
# Example 9 : Server Monitoring (Real-World Example)
# ==========================================================

"""
Monitor CPU usage.

Stop monitoring if CPU usage
becomes critical.
"""

print("========== Example 9 ==========")

cpu_usage = 60

while cpu_usage <= 100:

    print(f"CPU Usage : {cpu_usage}%")

    if cpu_usage >= 90:
        print("🔴 Critical CPU Usage!")
        break

    cpu_usage += 10

print()


# ==========================================================
# Example 10 : Countdown Timer
# ==========================================================

"""
A simple countdown using while.
"""

print("========== Example 10 ==========")

count = 5

while count > 0:

    print(count)

    count -= 1

print("🚀 Launch!")

print()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ while loops execute while a condition is True.
✔ Always update the loop variable.
✔ continue skips the current iteration.
✔ break exits the loop immediately.
✔ pass acts as a placeholder.
✔ while...else executes only if break is NOT used.
✔ break inside nested loops exits only the inner loop.
✔ while loops are widely used in login systems,
  chatbots, servers, automation, and monitoring tools.
"""

print("🎉 Day 12 - While Loop Practice Completed!")