"""
=============================================================
Day 14 - Variable Scope and Namespaces in Python
=============================================================

Objective:
Understand where variables are created, where they can be
accessed, and how Python manages variable visibility.

Topics Covered:

1. Global Variables
2. Local Variables
3. Local Scope vs Global Scope
4. Name Resolution
5. global Keyword
6. Modifying Global Variables

=============================================================
"""


# ==========================================================
# 1. Global Scope Variables
# ==========================================================

"""
Variables created outside a function are called
global variables.

They can be accessed anywhere inside the file,
including inside functions.
"""


print("\n========== Global Scope ==========")


model_accuracy = 0.95


def display_accuracy():

    print(f"Model Accuracy: {model_accuracy * 100}%")


display_accuracy()


print("Outside Function:", model_accuracy)



# ==========================================================
# 2. Local Scope Variables
# ==========================================================

"""
Variables created inside a function are called
local variables.

They exist only while the function is running.

They cannot be accessed outside the function.
"""


print("\n========== Local Scope ==========")


def count_tokens(text):

    token_count = len(text.split())

    return token_count


result = count_tokens(
    "Python is widely used for AI development"
)


print("Token Count:", result)


# Uncommenting the below line will cause an error:

# print(token_count)

# Error:
# NameError: name 'token_count' is not defined



# ==========================================================
# 3. Local Variable with Same Name as Global Variable
# ==========================================================

"""
If a local variable has the same name as a global
variable, Python creates a separate local variable.

The global variable remains unchanged.
"""


print("\n========== Same Variable Name ==========")


accuracy = 0.95


def update_accuracy():

    accuracy = 0.85

    print(
        "Inside Function:",
        accuracy
    )


update_accuracy()


print(
    "Outside Function:",
    accuracy
)



# ==========================================================
# 4. Using global Keyword
# ==========================================================

"""
By default, Python treats assignments inside functions
as local variables.

To modify an existing global variable,
we use the global keyword.

Syntax:

global variable_name
"""


print("\n========== global Keyword ==========")


accuracy = 0.80


def change_accuracy():

    global accuracy

    accuracy = 0.90

    print(
        "Updated inside function:",
        accuracy
    )


change_accuracy()


print(
    "Updated outside function:",
    accuracy
)



# ==========================================================
# 5. Multiple Global Variables
# ==========================================================

"""
A function can access multiple global variables.
"""


print("\n========== Multiple Global Variables ==========")


application = "AI Chatbot"

version = "v1.0"


def show_application_details():

    print("Application:", application)

    print("Version:", version)


show_application_details()



# ==========================================================
# 6. Namespace Concept
# ==========================================================

"""
A namespace is a container that stores variable names
and their corresponding objects.

Python mainly has:

1. Global Namespace
   - Variables created at program level

2. Local Namespace
   - Variables created inside functions


Python searches variables in this order:

Local
 ↓
Enclosing
 ↓
Global
 ↓
Built-in

(LEGB Rule)
"""


print("\n========== Namespace Example ==========")


name = "Global Name"


def namespace_demo():

    name = "Local Name"

    print(name)


namespace_demo()

print(name)



# ==========================================================
# 7. Real World Example - Application Configuration
# ==========================================================

"""
Global configuration values are common in applications.

Example:

Database settings,
API configuration,
Environment settings.
"""


print("\n========== Real World Example ==========")


ENVIRONMENT = "Production"

MAX_CONNECTIONS = 100


def show_config():

    print("Environment:", ENVIRONMENT)

    print("Max Connections:", MAX_CONNECTIONS)


show_config()



# ==========================================================
# 8. Best Practices
# ==========================================================

"""
Best Practices:

✔ Prefer local variables whenever possible.

✔ Avoid unnecessary global variables.

✔ Use function parameters instead of globals.

✔ Use global keyword carefully.

✔ Keep functions independent and reusable.

"""


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Global variables are created outside functions.

✔ Local variables are created inside functions.

✔ Local variables exist only during function execution.

✔ Same variable names create separate local/global copies.

✔ The global keyword allows modifying global variables.

✔ Python follows LEGB rule for variable lookup:

    Local
    Enclosing
    Global
    Built-in


✔ Understanding scope prevents unexpected bugs.
"""


print("\n🎉 Day 14 - Variable Scope Completed!")