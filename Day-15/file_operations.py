"""
=============================================================
Day 15 - File Operations in Python
=============================================================

Objective:
Learn how to perform basic file operations in Python,
including reading, writing, appending, and navigating files.

Topics Covered:

1. Opening files
2. Reading files
3. Reading specific number of characters
4. tell() and seek()
5. Using with statement
6. Reading file as a list
7. Writing files
8. Appending files

=============================================================
"""

# ==========================================================
# 1. Reading a Text File
# ==========================================================

"""
Syntax:

file = open(file_path, mode)

Modes:

r  -> Read
w  -> Write (overwrites existing content)
a  -> Append
t  -> Text mode (default)
b  -> Binary mode
"""

print("\n========== Read Entire File ==========")

# Relative paths are recommended because they work
# across different operating systems and projects.

file = open("./config/configuration.txt", "rt")

content = file.read()

print(content)

# Always close files opened manually.
file.close()

print("File Closed:", file.closed)


# ==========================================================
# 2. Relative Path vs Absolute Path
# ==========================================================

"""
Relative Path
--------------
./config/configuration.txt

✔ Portable
✔ Recommended
✔ Works in GitHub projects

Absolute Path
--------------
C:\\Users\\Name\\Desktop\\project\\config.txt

✘ Depends on a specific computer
✘ Not recommended for reusable projects
"""

print("\n========== Relative Path Example ==========")

with open("./config/configuration.txt", "rt") as file:

    print(file.read())


# ==========================================================
# 3. Reading Limited Characters
# ==========================================================

"""
read(n)

Reads only 'n' characters.

The cursor automatically moves forward.
"""

print("\n========== Read Specific Characters ==========")

with open("./config/configuration.txt", "rt") as file:

    print(file.read(8))

    print(file.read(12))

    print(file.read(15))


# ==========================================================
# 4. tell() and seek()
# ==========================================================

"""
tell()

Returns the current cursor position.

seek(position)

Moves the cursor to a specified position.
"""

print("\n========== tell() and seek() ==========")

with open("./config/configuration.txt", "rt") as file:

    print(file.read(10))

    print("Current Position:", file.tell())

    file.seek(0)

    print("Cursor moved back to:", file.tell())

    print(file.read(15))


# ==========================================================
# 5. Using with Statement
# ==========================================================

"""
The with statement automatically closes the file.

Recommended approach.
"""

print("\n========== Using with Statement ==========")

with open("./config/configuration.txt", "rt") as file:

    print(file.read())

print("File automatically closed:", file.closed)


# ==========================================================
# 6. Reading File into a List
# ==========================================================

"""
splitlines()

Converts each line into a list element.
"""

print("\n========== splitlines() ==========")

with open("./config/configuration.txt", "rt") as file:

    lines = file.read().splitlines()

print(lines)

print(type(lines))

print("First Line :", lines[0])

print("Fourth Line:", lines[3])

print("Total Lines:", len(lines))


# ==========================================================
# 7. Writing to a File
# ==========================================================

"""
Write Mode (w)

✔ Creates a new file if it doesn't exist.
✔ Overwrites existing content if the file exists.
"""

print("\n========== Writing to File ==========")

with open("./config/new_configuration.txt", "wt") as file:

    file.write("This is Line1\n")

    file.write("This is Line2\n")

    file.write("This is Line3\n")

print("File created successfully.")


# ==========================================================
# 8. Appending to a File
# ==========================================================

"""
Append Mode (a)

Adds new content to the end of the file.

Existing content remains unchanged.
"""

print("\n========== Appending ==========")

with open("./config/new_configuration.txt", "at") as file:

    file.write("This is Line4\n")

    file.write("This is Line5\n")

print("Content appended successfully.")


# ==========================================================
# Summary
# ==========================================================

"""
Key Points

✔ open() opens a file.

✔ read() reads entire file.

✔ read(n) reads specific number of characters.

✔ tell() returns current cursor position.

✔ seek() moves the cursor.

✔ splitlines() converts file content into a list.

✔ write() overwrites existing content.

✔ append() adds content without deleting existing data.

✔ Always use with open() whenever possible.

✔ Prefer relative paths over absolute paths.
"""

print("\n🎉 Day 15 - File Operations Completed!")