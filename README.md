# Python for AI & Automation

Welcome to the **Python for AI** repository! This repository is a structured learning and reference guide designed to take you from the absolute basics of Python programming to building intelligent, API-connected AI applications and performing data analysis.

---

## 📂 Repository Structure

```text
python-for-ai/
├── assets/                    # Generated charts and visual artifacts
├── classes/                   # Object-Oriented Programming (OOP) examples
├── data/                      # Dataset exports (e.g., CSV files)
├── sales-analysis/            # Sales analytics module and datasets
├── .env                       # Environment variables (API keys)
├── .env.example               # Template for environment variables
├── .gitignore                 # Git ignore rules
├── control_flows.py           # Conditionals, match-case, loops, and custom switchers
├── database.py                # SQLite database CRUD operations and transactions
├── data_structures.py         # Lists, Tuples, Dictionaries, and Sets in depth
├── exception_handling.py      # Try-except-else-finally blocks, custom errors, and logging
├── external_tools.py          # Built-in modules & external package management (pip)
├── file_handling.py           # Reading, writing, and appending files using context managers
├── functions_1.py             # Function definition, scopes (local vs. global), and arguments
├── functions_2.py             # Advanced parameters, unpacking, and best practices
├── hello.py                   # Basics, primitive data types, operators, and string methods
├── learn_requests.py          # HTTP requests (GET, POST, PUT, PATCH, DELETE) & Groq LLM API
├── poem.txt                   # Sample text file for file handling exercises
├── python-for-ai.code-workspace # VS Code workspace settings
├── report.txt                 # Generated file handling report output
├── requirements.txt           # Project dependencies list
├── users.db                   # Local SQLite database file
├── working_with_apis.py       # Open-Meteo Weather API integration examples
└── working_with_data.py       # Data analysis with Pandas and visualization with Matplotlib
```

---




## 🚀 Key Topics Covered

### 1. Object-Oriented Programming (OOP) (`classes/`)
- **Classes & Objects**: Blueprints for defining custom data types with attributes and instance methods using `self`.
- **Core Pillars of OOP**:
  - **Encapsulation**: Bundling data and methods together and controlling access.
  - **Inheritance**: Reusing code by creating child classes from parent classes.
  - **Polymorphism**: Using unified interfaces for different data types or object subclasses.

### 2. Foundations & Core Concepts (`hello.py`, `control_flows.py`)
- **Syntax & Style**: Adhering to PEP 8 standards, proper indentation, and naming conventions.
- **Data Types**: Working with Integers, Floats, Strings, and Booleans.
- **Control Flow**: Implementing decisions using `if...elif...else`, `match...case`, and dictionary/class-based switch patterns.
- **Loops**: Iterating using `for` and `while` loops, with ranges and collections.

### 3. Data Structures (`data_structures.py`)
- **Lists**: Ordered, mutable collections with comprehensive indexing, slicing, and methods.
- **Tuples**: Ordered, immutable sequences ideal for fixed data and tuple unpacking.
- **Dictionaries**: Fast lookups via key-value pairs, nested dictionaries, and dictionary methods.
- **Sets**: Unordered collections of unique values with powerful set operations (union, intersection, difference).

### 4. Functions & Scope (`functions_1.py`, `functions_2.py`)
- **Reusability**: Creating and invoking functions with type hinting.
- **Parameters & Arguments**: Positional, keyword, and default parameters.
- **Scope**: Understanding local vs. global variables and proper state management.
- **Advanced Return**: Returning multiple values via tuples and handling mutable default arguments safely.

### 5. Error Handling & File Operations (`exception_handling.py`, `file_handling.py`)
- **Exception Handling**: Graceful error handling using `try`, `except`, `else`, `finally`, and logging modules.
- **File I/O**: Safe file handling using context managers (`with` statement) for reading, writing (`w`), and appending (`a`).

### 6. Modules, Packages & Environment (`external_tools.py`)
- **Standard Library**: Leveraging built-in modules (`math`, `random`, `datetime`, `os`, `json`).
- **Package Management**: Installing and managing libraries using `pip` and maintaining `requirements.txt`.
- **Environment Variables**: Securing API keys and sensitive credentials using `python-dotenv`.

### 7. Databases (`database.py`)
- **SQLite3**: Creating lightweight relational databases.
- **CRUD Operations**: Executing parameterized SQL queries for creation, bulk inserts, updates, deletes, and data retrieval (`fetchall`).

### 8. APIs & Web Requests (`learn_requests.py`, `working_with_apis.py`, `working_with_data.py`)
- **HTTP Methods**: Communicating with web servers and REST APIs using `GET`, `POST`, `PUT`, `PATCH`, and `DELETE`.
- **API Integrations**:
  - Fetching weather forecasts using the Open-Meteo API.
  - Interacting with Large Language Model (LLM) APIs (e.g., Groq API) securely using `.env` keys.
- **Data Analysis & Visualization**:
  - Processing API responses with **Pandas** DataFrames.
  - Visualizing trends using **Matplotlib** and exporting charts to `assets/`.
  - Saving processed datasets to CSV format.

---

## 🛠️ Getting Started

### Prerequisites
Make sure you have **Python 3.10+** installed on your system.

### 1. Clone or Open the Repository
Open the workspace in VS Code:
```bash
code python-for-ai.code-workspace
```

### 2. Create and Activate a Virtual Environment
```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and add your API keys:
```env
GROQ_API_KEY=your_actual_groq_api_key_here
```

---

## 📖 Running Examples
You can run any Python script directly from your terminal or IDE:
```bash
python hello.py
python working_with_data.py
python learn_requests.py
```

---

## 📜 License
This repository is intended for educational and skill-development purposes in Python programming and AI engineering.
