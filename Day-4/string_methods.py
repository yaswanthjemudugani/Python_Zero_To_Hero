"""
=============================================================
Day 04 - Python String Methods
=============================================================

Objective:
Learn how to use Python built-in string methods to modify,
clean, search, split, join, and process text data.

Topics Covered:
1. Case Conversion Methods
2. String Stripping
3. String Replacement
4. String Counting
5. String Splitting
6. String Joining
7. Prefix and Suffix Removal

Prerequisite:
Basic understanding of Python strings.

=============================================================
"""


# ==========================================================
# 1. STRING CASE CONVERSION METHODS
# ==========================================================

"""
Python provides built-in methods to change the letter case
of strings.

Methods:
.upper()       -> Converts all characters to uppercase
.lower()       -> Converts all characters to lowercase
.capitalize()  -> Converts first character to uppercase
.title()       -> Converts first letter of every word to uppercase
"""


model_output = "ai IS the future of everything!"

print("Original String:")
print(model_output)

print("\nUppercase:")
print(model_output.upper())

print("\nLowercase:")
print(model_output.lower())

print("\nCapitalize:")
print(model_output.capitalize())

print("\nTitle:")
print(model_output.title())


# ==========================================================
# 2. STRING STRIPPING
# ==========================================================

"""
strip() removes unwanted characters from the beginning
and end of a string.

By default:
- Removes spaces
- Removes tabs
- Removes new line characters

It can also remove custom characters.
"""


response = " ?? Hello, human! ?? "


print("\nOriginal Response:")
print(response)


# Remove spaces from both sides
print("\nAfter Default strip():")
print(response.strip())


# Remove specific characters
print("\nAfter Custom strip():")
print(response.strip(" ?"))


# ==========================================================
# 3. STRING REPLACEMENT
# ==========================================================

"""
replace(old, new)

Replaces an existing string value with a new value.
"""


text = (
    "ML is a critical component of modern AI. "
    "ML techniques are advancing rapidly."
)


print("\nOriginal Text:")
print(text)


updated_text = text.replace(
    "ML",
    "Machine Learning"
)


print("\nAfter Replacement:")
print(updated_text)


# ==========================================================
# 4. STRING COUNTING
# ==========================================================

"""
count()

Counts how many times a specific value appears.

Python is case-sensitive.

To perform case-insensitive counting:
1. Convert string to lowercase
2. Apply count()
"""


text = "AI is the FUture. Embrace the future of AI!"


future_count = text.lower().count("future")


print("\nNumber of times 'future' appears:")
print(future_count)


# ==========================================================
# 5. STRING SPLITTING
# ==========================================================

"""
split()

Converts a string into a list.

Commonly used when processing:
- Sentences
- CSV data
- Text files
"""


statement = "AI breakthrough at every step"


words = statement.split(" ")


print("\nSplit String:")
print(words)

print("\nData Type:")
print(type(words))


# ==========================================================
# 6. STRING JOINING
# ==========================================================

"""
join()

Combines list elements into a single string.

Syntax:

separator.join(list)
"""


terms = [
    "AI",
    "ML",
    "GenAI",
    "LLM",
    "NLP"
]


joined_terms = " | ".join(terms)


print("\nJoined String:")
print(joined_terms)


# ==========================================================
# 7. REMOVE PREFIX AND SUFFIX
# ==========================================================

"""
removeprefix()

Removes characters from the beginning.

removesuffix()

Removes characters from the end.
"""


url = "https://example.com"


domain = url.removeprefix("https://")


print("\nURL Without Prefix:")
print(domain)


filename = "state_of_ai_2025.pdf"


file_name = filename.removesuffix(".pdf")


print("\nFilename Without Extension:")
print(file_name)
