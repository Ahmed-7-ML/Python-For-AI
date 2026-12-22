"""
- Functions -> Create reusable blocks of code that do specific tasks. Instead of writing the same code multiple times, you write it once as a function and call it whenever needed.
- Think of functions like:
    - A recipe you can follow multiple times
    - A machine that takes input and produces output
    - A named shortcut for complex operations
- Why use functions?
    1. Don’t repeat yourself: Write code once, use it many times
    2. Stay organized: Break complex programs into smaller pieces
    3. Fix bugs easier: Change code in one place, affects everywhere
    4. Test your code: Test each function separately

- To use the functions:
    -> Call/Invoke the Functions with needed parameters if existed

- Function Syntax:
def <function_name>(<param1>: <type>, ..) -> <return_type>:
    # Block Must be indented
    pass

1. `def`: keyword that creates a function
2. Function Name followed by parenthesis ()
    - Type Hinting of Params and Returns
3. Colon : to start the function body
4. Indented code block (body)

- Naming Functions:
    - use lowercase letters
    - separate words with underscores
    - be descriptive about it does
-------------

Variable Scope: Local vs. Global
-> Variables in Python have a “scope” - where they can be accessed and used.

1. Local Variables:
    - Variables inside a function only exists within that function.

2. Global Variables:
    - Variables created outside the functions can be accessed anywhere.
    
NOTE: To change a global variable inside a function -> use `global` keyword.
NOTE: Avoid using global when possible. It makes code harder to understand and debug. Instead, pass values as parameters and return results.
NOTE: When a local and global variable have the same name, the local variable “shadows” the global one inside the function. Python always uses the local version first.

Common mistakes:
    - Forgetting parentheses when calling
    - Forgetting the colon :
    - Bad indentation
"""

def greet_user() -> str:
    return "Hello, user!"

# Call the Function
print(greet_user())

def greet_user(name: str) -> str:
    return f"Hello, {name}"

# Function accepts data
print(greet_user(name='ahmed'))

def check_weather():
    temperature = 25
    if temperature > 30:
        print("It's hot!")
    else:
        print("Nice weather!")


# Use the function
check_weather()

def calculate_total():
    # local variables
    price = 100
    tax = price * 0.1
    print(f"Total: {price + tax}")

calculate_total()

# This fails - price doesn't exist outside the function
# print(price)  # NameError: name 'price' is not defined


# Global Variable
discount_rate = 0.15
def apply_discount(price):
    discount = price * discount_rate  # Can read global variable
    return price - discount

result = apply_discount(100)
print(result)

# Modifying global variables
counter = 0
def increment():
    global counter  # Declare we want to modify the global variable
    counter += 1

increment()
increment()
increment()
print(counter) # 3

# Instead of Global Variables -> Bad Practice
# Use parameters and returns -> Best practice
def add_amounts(curent_total, amount):
    return curent_total + amount

total = 0
total = add_amounts(total, 10)
total = add_amounts(total, 10)
print(total)

name = "ahmed"
def get_name():
    global name
    print(name)

get_name()

lname = "ahmed"
def get_name():
    lname = "akram"
    print(lname)

get_name()
