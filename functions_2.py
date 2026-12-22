"""
* Parameters: Pass data into your functions instead of Hardcoding
NOTE: The values you pass when calling a function are called “arguments”. The variables in the function definition are “parameters”. Many people use these terms interchangeably.
NOTE: Put parameters with defaults at the end. Required parameters come first, optional ones last.

* Difference between print and return:
    - print(): dispay text into terminal and returns None
    - return:  get the value back but not displayed
    NOTE: When Python hits a return statement, it immediately exits the function. Any code after return won’t run.
    NOTE: Use return when you need to use the result elsewhere. Use print when you just want to display information.
    NOTE: Functions without explicit return statements return None:

! Common Mistakes:
    - Wrong number of arguments
    - Don't use lists as defaults
    - Forgetting to return
    - Code after return
        ```def get_status():
            return "Done"
            print("This never prints!")  # Unreachable
        ```
    - Printing instead of returning
"""

def get_full_name(fname: str, lname: str = "johnny") -> str:
    """Return Full Name: First + Last"""
    return fname + " " + lname

# Positional Parameters -> Order matters
# As we define into the function head -> fname is first parameter then lname.
get_full_name("ahmed", "akram")

# Keyword = Named Parameters
get_full_name(lname="ahmed", fname="akram")

# Default Parameters -> Optional
get_full_name("Elkabber") # lname by default = johnny
get_full_name("Elkabber", "Awaay")

def create_profile(name, age, city):
    print(f"{name}, {age}, from {city}")

# Positional arguments (order matters)
create_profile("Alice", 25, "NYC")

# Keyword arguments (order doesn't matter)
create_profile(city="NYC", age=25, name="Alice")
create_profile(name="Bob", city="LA", age=30)

# ---------------------------------------------------------------------------------

def introduce(name):
    print(f"My name is {name}")

name = introduce("ahmed")
print(name) # None

def introduce(name):
    return f"My name is {name}"

name = introduce("ahmed")
print(name)  # ahmed

# ---------------------------------------------------------------------------------
def greet(name, age):
    print(f"Hi {name}, you're {age}")

# Wrong - too few arguments
# greet("Alice")  # TypeError!

# Wrong - too many arguments
# greet("Alice", 25, "NYC")  # TypeError!

# Right
greet("Alice", 25)

def double(n):
    return n * 2

result = double(4)
total = double(5) + double(3)

if double(7) > 10:
    print("Big number!")

# Python can return multiple values as a tuple:
def get_min_max(numbers: list):
    return min(numbers) , max(numbers)

# Unpacking Tuple -> Get both values
minimum, maximum = get_min_max([5, 2, 8, 1, 9])
print(f"Min: {minimum}, Max: {maximum}")  # Min: 1, Max: 9

# Or as a Tuple
result = get_min_max([5, 2, 8, 1, 9])
print(result)
type(result)

# Wrong - don't use lists as defaults
def add_item(item, list=[]):
    list.append(item)
    return list

# Right - use None and create new list
def add_item(item, list=None):
    if list is None:
        list = []
    list.append(item)
    return list
