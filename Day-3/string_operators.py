"""
=============================================================
Day 03 - Working with Strings
=============================================================

Objective:
Learn how to create, display, and manipulate strings.

Topics Covered:
1. Creating Strings
2. Single & Double Quotes
3. Escape Characters
4. Multi-line Strings
5. New Line Character
6. String Concatenation
7. UTF-8 Characters (Emoji Support)
"""

# ==========================================================
# 1. Creating Strings
# ==========================================================

model_summary = "This AI model predicts stock trends."
prediction_message = "AI will revolutionize industries!"

print(model_summary)
print(prediction_message)

print()

# ==========================================================
# 2. Quotes Inside Strings
# ==========================================================

# Use the backslash (\) to escape special characters.

message = "AI says, I'm here to assist you."

print(message)

print()

# ==========================================================
# 3. Multi-line Strings
# ==========================================================

ai_response = """
Hello there!

I'm an AI assistant.

Feel free to ask me anything.
"""

print(ai_response)

# ==========================================================
# 4. New Line Character
# ==========================================================

print(
    "Welcome to AI Bot\n"
    "Your virtual assistant\n"
    "Here to assist with all things tech!"
)

print()

# ==========================================================
# 5. Escape Character
# ==========================================================

print("\\ is used as the escape character in Python.")

print()

# ==========================================================
# 6. String Concatenation
# ==========================================================

gen_ai_message = (
    "Generative AI has transformed how we create content. "
    "From text generation to image synthesis, "
    "AI acts as a creative partner."
)

print(gen_ai_message)

print()

# ==========================================================
# 7. UTF-8 Characters
# ==========================================================

print("Python fully supports Unicode.")

print("🚀")
print("🤖")
print("🐍")
