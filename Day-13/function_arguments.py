"""
=============================================================
Day 13 - Function Arguments in Python
=============================================================

Objective:
Learn how to pass data to functions using different types
of arguments.

Python supports five types of function arguments:

1. Positional Arguments
2. Keyword (Named) Arguments
3. Default Arguments
4. Arbitrary Positional Arguments (*args)
5. Arbitrary Keyword Arguments (**kwargs)

=============================================================
"""


# ==========================================================
# 1. Positional Arguments
# ==========================================================

"""
Positional arguments are assigned based on their position.

The order of values is very important.

Syntax:
function(arg1, arg2, arg3)
"""


def display_weather(temperature, humidity, wind_speed):
    """Display today's weather information."""

    print(f"Temperature : {temperature}°C")
    print(f"Humidity    : {humidity}%")
    print(f"Wind Speed  : {wind_speed} km/h")


print("\n========== Positional Arguments ==========")

display_weather(30, 75, 15)


# ==========================================================
# 2. Keyword (Named) Arguments
# ==========================================================

"""
Keyword arguments use the parameter names.

The order does NOT matter because Python matches
arguments by their names.

Syntax:

function(parameter=value)
"""

print("\n========== Keyword Arguments ==========")

display_weather(
    humidity=80,
    wind_speed=20,
    temperature=28
)

display_weather(
    temperature=25,
    wind_speed=18,
    humidity=70
)


# ==========================================================
# Mixing Positional and Keyword Arguments
# ==========================================================

"""
Positional arguments must always come first.

✔ Correct

display_weather(30, humidity=80, wind_speed=20)

❌ Incorrect

display_weather(humidity=80, 30, wind_speed=20)
"""

print("\n========== Mixed Arguments ==========")

display_weather(32, humidity=60, wind_speed=25)


# ==========================================================
# 3. Default Arguments
# ==========================================================

"""
Default arguments already contain a value.

If no value is passed, Python uses the default.

Default parameters are optional.
"""


def adjust_lighting(room, brightness=75, color_temperature=4000):
    """Display room lighting settings."""

    print(f"\nRoom              : {room}")
    print(f"Brightness        : {brightness}%")
    print(f"Color Temperature : {color_temperature}K")


print("\n========== Default Arguments ==========")

# Uses default values
adjust_lighting("Living Room")

# Changes only brightness
adjust_lighting("Kitchen", brightness=50)

# Changes both values
adjust_lighting("Bedroom", 90, 3500)

# Uses default color temperature
adjust_lighting("Office", 60)


# ==========================================================
# 4. Arbitrary Positional Arguments (*args)
# ==========================================================

"""
*args allows a function to receive any number
of positional arguments.

Python stores them inside a tuple.
"""


def calculate_total_cost(base_cost, *additional_costs):
    """Calculate total project cost."""

    print("\nAdditional Costs :", additional_costs)

    total = base_cost + sum(additional_costs)

    print("Total Cost :", total)


print("\n========== *args ==========")

calculate_total_cost(500)

calculate_total_cost(
    500,
    100,
    250,
    75,
    125
)


# Another example


def create_hashtags(*tags):
    """Join multiple hashtags into a single string."""

    return " ".join(tags)


print("\n========== Another *args Example ==========")

print(create_hashtags())

print(create_hashtags(
    "#Python",
    "#AI",
    "#MachineLearning"
))


# ==========================================================
# 5. Arbitrary Keyword Arguments (**kwargs)
# ==========================================================

"""
**kwargs allows a function to receive any number
of keyword arguments.

Python stores them inside a dictionary.
"""


def display_user_info(**user_data):
    """Display user information."""

    for key, value in user_data.items():
        print(f"{key} : {value}")


print("\n========== **kwargs ==========")

display_user_info(
    name="Alice",
    age=28,
    membership="Premium"
)

print()

display_user_info(
    name="Bob",
    city="Hyderabad"
)

print()

display_user_info()


# ==========================================================
# Summary
# ==========================================================

"""
Key Points:

✔ Positional arguments depend on order.

✔ Keyword arguments use parameter names.

✔ Positional arguments must come before keyword arguments.

✔ Default arguments make parameters optional.

✔ *args accepts multiple positional arguments
  and stores them in a tuple.

✔ **kwargs accepts multiple keyword arguments
  and stores them in a dictionary.

✔ Functions become more flexible by using
  default values, *args, and **kwargs.
"""

print("\n🎉 Day 13 - Function Arguments Completed!")