"""
=============================================================
Day 14 - Dictionary Packing & Unpacking in Python
=============================================================

Objective:
Learn how Python handles dynamic keyword arguments using
dictionary packing and unpacking.

Topics Covered:

1. Dictionary Packing using **kwargs
2. Accessing packed dictionary values
3. Dictionary Unpacking using **
4. Passing dictionary values into functions
5. Real-world examples

=============================================================
"""


# ==========================================================
# 1. Dictionary Packing (**kwargs)
# ==========================================================

"""
When we don't know how many keyword arguments
a function will receive, we use **kwargs.

Python automatically packs all keyword arguments
into a dictionary.

Example:

function(name="Alice", age=30)

becomes:

{
    "name": "Alice",
    "age": 30
}

"""


def save_user_info(**user_data):
    """
    Store and display user information.

    **user_data collects all keyword arguments
    into a dictionary.
    """

    print("\nUser Information:")

    print(user_data)

    print(type(user_data))


print("\n========== Dictionary Packing ==========")


save_user_info(
    name="Alice",
    age=30,
    location="Hyderabad",
    membership="Premium"
)


# ==========================================================
# 2. Accessing Packed Dictionary Values
# ==========================================================

"""
Since **kwargs creates a dictionary,
we can use normal dictionary operations.
"""


def display_profile(**profile):

    print("\nProfile Details:")

    for key, value in profile.items():

        print(f"{key} : {value}")


print("\n========== Accessing Packed Data ==========")


display_profile(
    name="Yaswanth",
    role="DevOps Engineer",
    experience=8
)


# ==========================================================
# 3. Dictionary Unpacking (**dictionary)
# ==========================================================

"""
Dictionary unpacking expands dictionary key-value pairs
and passes them as function arguments.

The dictionary keys must match
the function parameter names.

Example:

server = {
    "ip": "127.0.0.1",
    "port": 3306
}

connect(**server)

is equivalent to:

connect(
    ip="127.0.0.1",
    port=3306
)

"""


def connect_to_server(ip, port, username, password):
    """
    Connect to a server using credentials.
    """

    print("\nConnecting to Server")

    print(f"IP Address : {ip}")
    print(f"Port       : {port}")
    print(f"Username   : {username}")


print("\n========== Dictionary Unpacking ==========")


server_info = {

    "ip": "192.168.1.100",
    "port": 22,
    "username": "admin",
    "password": "secret123"

}


connect_to_server(**server_info)



# ==========================================================
# 4. Dictionary Unpacking Order
# ==========================================================

"""
When unpacking dictionaries:

✔ Order does not matter.

Python matches dictionary keys
with function parameter names.
"""


print("\n========== Order Does Not Matter ==========")


database_config = {

    "password": "mysql123",
    "username": "root",
    "port": 3306,
    "ip": "localhost"

}


connect_to_server(**database_config)


# ==========================================================
# 5. Combining Normal Arguments and **kwargs
# ==========================================================

"""
Functions can have normal parameters
and **kwargs together.

Normal parameters must come first.
"""


def create_user(user_id, **details):

    print("\nUser ID:", user_id)

    print("Additional Details:")

    for key, value in details.items():

        print(f"{key}: {value}")


print("\n========== Normal Arguments + **kwargs ==========")


create_user(
    101,
    name="Bob",
    role="Developer",
    active=True
)


# ==========================================================
# 6. Real World API Configuration Example
# ==========================================================

"""
Many Python frameworks use dictionary unpacking.

Example:

API configuration,
cloud settings,
database connections.

"""


def deploy_application(app_name, region, instances):

    print("\nDeployment Information")

    print(f"Application : {app_name}")

    print(f"Region      : {region}")

    print(f"Instances   : {instances}")


print("\n========== Real World Example ==========")


deployment_config = {

    "app_name": "AI-Agent-Service",
    "region": "ap-south-1",
    "instances": 3

}


deploy_application(**deployment_config)



# ==========================================================
# 7. Difference Between Packing and Unpacking
# ==========================================================

"""
Dictionary Packing:

Function receives multiple keyword arguments.

Example:

def func(**data):


Input:

func(name="Alice", age=30)


Output:

{
"name":"Alice",
"age":30
}


----------------------------------------------


Dictionary Unpacking:

Dictionary values are expanded into arguments.

Example:

func(**dictionary)


"""


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ **kwargs packs keyword arguments into a dictionary.

✔ **dictionary unpacks dictionary values into
  function arguments.

✔ Dictionary keys must match function parameter names.

✔ Argument order does not matter during unpacking.

✔ **kwargs makes functions flexible.

✔ Dictionary unpacking is commonly used in:

    - APIs
    - FastAPI
    - Flask
    - Cloud automation
    - Configuration management

"""


print("\n🎉 Day 14 - Dictionary Packing & Unpacking Completed!")