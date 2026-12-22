# What is programming ?
# --> Writing Instructions to Computers
#       Computers are very literal, so you must be highly specific
#       and instruct them in the correct order of operations to
#       successfully automate tasks, build AI agents, or create models.

# Basic Programming Operations:-
# --> Store Information
# --> Make Decisions
# --> Repeat Actions
# --> Calculate Things

# PEP8(Python Enhancement Proposal 8) : Python Style Guide
# 1. Unique 4 Spaces for Indentation
# 2. Limiting Lines to 79 Characters
# 3. Naming Conventions : user_name instead of userName
# 4. Where to put spaces around operators

# -----------------------------------------------------------------------------

print("Hello, World!")
# Line 1: Python reads this
# Python converts it to machine instructions
# Python executes: display "Hello, World!"
# You see: Hello, World!

print("I'm learning Python for AI")
# Line 2: Same process

print("My name is Ahmed Akram Amer")
print("Today is a great day to code!")

# -----------------------------------------------------------------------------

# Primitive Data Types:
# 1. Numbers -> (Whole Numbers = int) & (Decimals = float)
# 2. Text -> Strings
# 3. Boolean -> True / False

# Variables Naming Rules:
# 1. Can't start with a Number or Symbol except _
# 2. Can't Contain Symbols except _
# 3. No Spaces
# 4. No Python Keywords / Reserved Words
# 5. Can contain numbers but not in the start
# 6. UPPER CASE Name != lower case name

name = 'Alice'    # String = Text
age = 23          # Whole Number
is_student = True # Boolean
gpa = 3.71        # Float(Decimal) Number

first_name = "Ahmed"
last_name = "Akram"

# Concatenation : using `+` between 2 strings
full_name = first_name + " " + last_name

print(full_name)

# Repetition : using `*` to a string
print("-"*11)

# len(): function to Return the number of items in a container.
# Container: String, List, Tuple, ...etc.
len(full_name)

print(is_student)

can_vote = age >= 18
print(f"Can he vote ? : {can_vote}")

if can_vote:
    print("You can Enter.")
else:
    print("Go to hell.")

# = : Assignment Operator
# == : Equlaity Operator

# Equality
print(age == 25)     # False - equals
print(age != 30)     # True - not equals

# Greater/Smaller/Less than
print(age > 20)      # True - greater than
print(age < 30)      # True - less than
print(age >= 25)     # False - greater or equal
print(age <= 25)     # True - less or equal

# -----------------------------------------------------------------------------

# Operators are symbols that perform operations on values.
# Think of them as the “verbs” of programming - they make things happen!

# Basic math
print(10 + 3)   # 13 - Addition
print(10 - 3)   # 7  - Subtraction
print(10 * 3)   # 30 - Multiplication
print(10 / 3)   # 3.333... - Division (always gives float)

# Special operators
print(10 // 3)  # 3  - Floor division (rounds down)
print(10 % 3)   # 1  - Modulo (remainder)
print(10 ** 3)  # 1000 - Exponent (power)

# Order of operations -> Python follows math rules(PEMDAS)
result = 2 + 3 * 4      # 14 (not 20!)
result = (2 + 3) * 4    # 20 (parentheses first)

age = 18

print(age == 18)    # True  - Equal to
print(age != 21)    # True  - Not equal to
print(age > 17)     # True  - Greater than
print(age < 20)     # True  - Less than
print(age >= 18)    # True  - Greater than or equal
print(age <= 18)    # True  - Less than or equal

# !
print(5 == 5.0)

age = 25
has_license = True

# AND - both must be true
can_drive = age >= 16 and has_license
print(can_drive)  # True

# OR - at least one must be true
day = "Saturday"
is_weekend = day == "Saturday" or day == "Sunday"
print(is_weekend)  # True

# NOT - reverses the value
is_adult = age >= 18
is_child = not is_adult
print(is_child)  # False

# Truth Tables:

# AND: Both must be True
print(True and True)    # True
print(True and False)   # False
print(False and False)  # False

# OR: At least one must be True
print(True or True)    # True
print(True or False)    # True
print(False or False)   # False

# NOT: Flips the value
print(not True)         # False
print(not False)        # True

# Assignment shortcuts
# These shortcuts update variables in place:
score = 20
# score = score + 10

score += 10    # score = score + 10
score -= 2     # score = score - 2
score *= 3     # score = score * 3
score /= 5     # score = score / 5
score //= 10   # score = score // 10
score **= 2    # score = score ** 2
score %= 12    # score = score % 12

# -----------------------------------------------------------------------------

# String Methods
text = "Python Programming"

# 1. Changing the Letter Case
print(text.lower())
print(text.upper())
print(text.swapcase())
print(text.title())
print(text.capitalize())

# 2. Cleaning strings
print("   Hello, World!   ".strip())
print("   Hello, World!   ".lstrip())
print("   Hello, World!   ".rstrip())

# Trim Spaces by default left, right or both

# Here Trim a Specific Character
price = "$19.99"
print(price.strip("$"))


# 3. Finding and replacing
message = "I love Python programming with Python"

# Check if something exists -> True/False
print("Python" in message)
print(message.startswith("I"))
print(message.endswith("Python"))

# Find Position
print(message.find("Python"))     # 7 (first occurrence)
print(message.index("Python"))     # 7 (first occurrence)

# Returns -1 if character is not exists
print(message.find("C++"))

# Raise ValueError: substring not found
# if character is not exists
print(message.index("C++"))

print(message.count("Python"))

# 4. Replace substring
new_message = message.replace("Python", "Java")
print(new_message)

# text = 'It's Python' -> Mismatched Quotes
# Escape or use different quotes
text = "It's Python"  # Double quotes outside
text = 'It\'s Python'  # Escape the apostrophe

# -----------------------------------------------------------------------------

import requests

# Download a Webpage
response = requests.get("https://api.github.com")
print(response)
print(response.status_code)
