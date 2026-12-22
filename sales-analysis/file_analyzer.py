"""
REFRENCE: https://python.datalumina.com/practical-python/python-paths#using-backslashes-on-mac-linux

* Practical Python:
    - From Scripts to Programs (organized, maintainable).
    - Real projects have multiple files, folders and resources.
    - Sales Analysis Project:
        1. Setup a project -> create organized folder structure.
        2. Understand paths -> Learn how python finds your files.
        3. Work with data -> Read CSV files and save as JSON.
        4. Organize code -> Split code into reusable functions.
    python-for-ai/
        ├── hello.py              # Your existing practice file
        └── sales-analysis/       # New project folder
            ├── data/             # CSV files and data
            └── output/           # Generated files
            └── analyzer.py
            └── helpers.py

* Understanding File Paths:
    # When your script runs from sales-analysis folder
    "data/sales.csv"           # Look in the data subfolder
    "output/report.json"       # Save to the output subfolder

* Mental Model
    NOTE: 1. When working with multiple files, always think about two things:
        1. Where am i ?                 # What folder is my python script in ?
        2. Where do i want to go ?      # What file or module do i need ?
    NOTE: 2. Then navigate:
        1. Going down into subfolders -> use / for files or . for imports
        2. Going up to parent folders -> use ../ for files , Add to sys.path for imports
        3. Same folder -> Just use the file name

# !From script.py, accessing different locations:
    "data/sales.csv"        # Down into data folder
    "../config.json"        # Up one level
    "helper.py"             # Same folder

# !For imports:
    import helper           # Same folder - no path needed!
    import data.processor   # Down into data folder

# !Parent folder imports need sys.path:
    import sys
    sys.path.append("..")   # Add parent to path
    import parent_module    # Now you can import

* Finding your files:
```
my-project/
├── script.py
├── data.txt
└── folder/
    └── other.txt
```
If you run script.py:
```
# Python can find these:
    open("data.txt")           # Same folder
    open("folder/other.txt")   # Subfolder

# Python CAN'T find these (they don't exist from here):
    open("other.txt")          # Wrong! It's in a subfolder
    open("../parent.txt")      # Looking in parent folder
```

* Regular files (CSV, TXT, JSON):
    - Use `open()` or file-reading functions
    - Nedd the exact path from your current directory
    - Use forward slashes : data/sales.csv
        ```
        # Reading a CSV file - needs exact path
        with open("data/sales.csv", "r") as file:
            content = file.read()
        ```

* Python Modules:
    - Use `import` statements
    - Python searches in multiple locations (sys.path)
    - Use dots instead of slashes: folder.module
        ```
        # Importing a module - Python searches for it
        import mymodule                    # Looks for mymodule.py
        from folder.utils import helper    # Looks for folder/utils.py
        ```


* Best practices:
    1. Keep data separate -> Don't mix code and data files
    2. Use clear names -> `data` for input files and `output` for results
    3. Simple Structure -> Keep your main script at the project-level
    4. Test as uou go -> By Interactive Mode (Shift + Enter)
"""

import os

# Check if we're in the right place -> currebt working directory
print("Current directory:", os.getcwd())

# Check if our data file exists
data_path = "data/sales.csv"
if os.path.exists(data_path):
    print(f"✅ Found {data_path}")
else:
    print(f"❌ Cannot find {data_path}")
    print("Make sure you're running from the sales-analysis folder!")

import sys
print(sys.path)  # List of folders Python checks

'''
The list includes:
    The folder containing your script
    Python’s built-in library folders
    Installed packages
'''

# * Sometimes you need Python to look in additional places:

# Add a folder to python's search path
path = r'e:\DataScience Bootcamp\Different Platforms\Flyrank.AI\Python\python-for-ai\sales-analysis'
sys.path.append(path)