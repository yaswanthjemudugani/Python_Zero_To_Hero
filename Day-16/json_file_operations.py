"""
==========================================================
Day-16 - JSON File Operations
==========================================================

Topics Covered:

- Reading JSON files
- json.load()
- Accessing nested JSON values
- JSON data types
- API JSON responses
- response.json()
- json.loads()

==========================================================
"""


import json
import requests


# ==========================================================
# 1. Reading JSON File
# ==========================================================

"""
JSON (JavaScript Object Notation)

Commonly used for:

- API responses
- Configuration files
- Application settings
- AI model parameters


JSON Object:

{
    "name": "AI Model",
    "version": "1.0"
}


JSON objects are converted into Python dictionaries.
"""


Input_json_file = "./config/sample.json"


with open(Input_json_file, mode="r") as json_file:

    config = json.load(json_file)


print(config)

print(type(config))



# ==========================================================
# 2. Accessing Nested JSON Data
# ==========================================================

"""
JSON data can contain nested objects.

Access nested values using dictionary keys.
"""


print("\n========== JSON Values ==========")


print(config["default_parameters"]["temperature"])

print(config["user_prompts"]["farewell_message"])



# ==========================================================
# 3. Looping Through JSON Data
# ==========================================================


print("\n========== Looping JSON Data ==========")


for key, value in config.items():

    print(f"{key}: {value}")



# ==========================================================
# 4. JSON Data Types
# ==========================================================

"""
JSON supports:

String  -> Python str
Number  -> Python int / float
Boolean -> Python True / False
Array   -> Python list
Object  -> Python dictionary
"""


sample_data = {

    "application": "AI Chatbot",

    "version": 1,

    "active": True,

    "models": [
        "GPT",
        "Claude",
        "Gemini"
    ]
}


print("\n========== JSON Data Types ==========")

print(sample_data)

print(type(sample_data))



# ==========================================================
# 5. Parsing JSON Data from API
# ==========================================================

"""
Most APIs return data in JSON format.

Flow:

Python Request
        |
        ↓
API Server
        |
        ↓
JSON Response
        |
        ↓
Python Dictionary / List
"""


print("\n========== API JSON Response ==========")


API_URL = "https://jsonplaceholder.typicode.com/posts"


response = requests.get(API_URL)


print(response)



# ==========================================================
# 6. HTTP Status Codes
# ==========================================================

"""
HTTP Status Codes:

2xx -> Successful response

3xx -> Redirection

4xx -> Client error

5xx -> Server error
"""


print("\n========== Status Code ==========")


print(response.status_code)



# ==========================================================
# 7. Convert API Response into Python Object
# ==========================================================

"""
response.json()

Converts JSON response into:

- Python Dictionary
- Python List
"""


data = response.json()


print("\n========== API Data ==========")


print(type(data))

print(data[0])


print("Post ID:", data[0]["id"])

print("Title:", data[0]["title"])



# ==========================================================
# 8. json.loads()
# ==========================================================

"""
json.loads()

Converts JSON string into Python object.


Difference:

json.load()
-------------
Reads JSON data from file.


json.loads()
-------------
Reads JSON data from string.
"""


json_string = """
{
    "application": "AI Agent",
    "version": "1.0",
    "active": true
}
"""


python_object = json.loads(json_string)


print("\n========== json.loads Example ==========")


print(python_object)

print(type(python_object))



# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

- json.load()
    Reads JSON data from a file.

- json.loads()
    Converts JSON string into Python object.

- JSON objects become Python dictionaries.

- JSON arrays become Python lists.

- response.json()
    Converts API response into Python data.

JSON is commonly used in:

- REST APIs
- FastAPI applications
- AI applications
- Cloud automation
- Configuration management
"""