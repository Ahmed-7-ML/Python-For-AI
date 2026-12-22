"""
* Python comes with many built-in functions, but its real power comes from external packages.
---> These are pre-written code libraries that add new capabilities.

* Packages are just Python files containing code - typically combinations of functions and classes. 
---> When you import a package, you’re bringing that functionality into your project.

* Two types of packages:
    1. `Built-in` => Come with Python installation (already in your environment)
    2. `External` => Downloaded from the internet into your virtual environment folder

* Python Ecosystem:
    - Python has packages for everything:
        - Web Scraping: Extract data from websites
        - Data Analysis: Process spreadsheets and databases
        - AI/ML: Build intellignet applications
        - APIs: Connect to online services
        - Automation: Control your computer

* Package Examples:
    - `requests` - Make web requests
    - `pandas` - Work with data tables
    - `beautifulsoup4` - Parse HTML
    - `openai` - Use AI models
    - `python-dotenv` - Manage secrets

--------------------------------------------------------------------------------------

- `Module`: Single Python File (e.g. math.py)
- `Package`: Folder containig multiple modules (e.g. src/)
- `Function`: Reusable block of code
- `Class`: Blueprint for creating objects

Think of it like this:
    - A module is like a toolbox
    - A package is like a garage with multiple toolboxes
    - A function is like a specific tool (hammer, screwdriver)
    - A class is like a blueprint for building tools

NOTE: ! Avoid `from module import *` as it can cause naming conflicts and makes code harder to understand.

* Install Packages:
    # Install a package
        > pip install requests

    # Install specific version
        > pip install requests==2.28.0

    # Install multiple packages
        > pip install pandas numpy matplotlib

NOTE: Always ensure your virtual environment is activated before installing! 
    This is the #1 source of import errors. 
    Always use virtual environments for projects. They prevent package conflicts between different projects.
    If you get “ModuleNotFoundError” after installing, you probably installed to the wrong environment.

* Sharing your project: requiremnts.txt
---> When you share your Python project, others need to know which packages to install. The standard way is using a requirements.txt file:

! List all project's packages: `pip freeze > requirements.txt`
! requirements.txt: text-file contains the librarires you use in the project and the versions
! Installing from requirements.txt: `pip install -r requirements.txt`

NOTE: `uv` - a modern, faster alternative to pip that makes package management even easier.

Where to find packages:
    - PyPI - Official Python package index
    - Awesome Python - Curated list
    - ChatGPT - Ask “What Python package should I use for [task]?” - Great for recommendations and comparisons
    - Google “Python package for [task]”

"""

# * Common Built-in Modules

# Pattern 1: Import the whole module
import math  # * Brings the entire math toolbox

print(math.sqrt(144))

# Pattern 2: Import specific items from a module
from math import sqrt, pi  # * takes just the pi & sqrt tools from the math toolbox

print(sqrt(16)) # direct without math.
print(f"PI = {pi}")

radius = 3.5
circle_area = pi * radius ** 2

# -------------------------------------------------------------------------------------------
import random

# Return random integer in range [a, b], including both end points.
number = random.randint(1, 10)
print(number)

# Choose a random element from a non-empty sequence.
choice = random.choice(["apple", "banana", "orange"])
print(choice)

# -------------------------------------------------------------------------------------------
import datetime
today = datetime.date.today()
print(today)

# -------------------------------------------------------------------------------------------
import os
current_dir = os.getcwd()
print(current_dir)

# -------------------------------------------------------------------------------------------
import json
data = {
    "name": "ahmed",
    "age": 23
}

# Serialize obj to a JSON formatted str.
json_string = json.dumps(data)

# -------------------------------------------------------------------------------------------
import pandas as pd  # => Data Analysis
import requests      # => Web Requests

# Sends a GET request.
# Change it to a Real URL
response = requests.get("https://api.example.com/data")

# Decodes the JSON response body (if any) as a Python object.
data = response.json()

data = {
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['NYC', 'LA', 'Chicago']
}

df = pd.DataFrame(data)
print(df)

