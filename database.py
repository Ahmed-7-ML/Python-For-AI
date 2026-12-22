"""
Python’s built-in sqlite3 module lets you:
- create, query, and manage lightweight relational databases stored in a single file.
- SQLite ships with Python, requires no server, and is perfect for prototypes, local analytics, and embedded apps.
- wraps the SQLite engine so that any Python script can open a .db file, issue SQL commands, and persist changes with minimal overhead.

- A connection object represents the database file, while a cursor acts as a conduit for sending parameterized SQL statements and retrieving results.

- Typical workflows follow a CRUD cycle: 
    - create tables, 
    - insert rows, 
    - read data with SELECT and fetch methods,
    - update or delete as needed, 
    - then commit the transaction and close the connection. 
- Because SQLite is serverless and transactional, these operations behave atomically, making it a robust choice for small to medium datasets.
"""

import sqlite3

# Make a Connection to Existing DB File (If not exists, it will be created)
conn = sqlite3.connect('users.db')

# Make a Cursor to Execute SQL Commands
cursor = conn.cursor()

# --> 1. Create
# Create userinfo Table
command = '''CREATE TABLE IF NOT EXISTS userinfo(
    user_id INTEGER PRIMARY KEY,
    fname TEXT,
    lname TEXT,
    age INTEGER,
    address TEXT
)
'''
cursor.execute(command)

# Bulk Insert with enumerate(): supplies sequential user IDs
# Parameterized queries guard against SQL injection.
command = '''INSERT INTO userinfo(user_id, fname) 
            VALUES(?, ?)
'''
names = ['Ahmed', 'Mohamed', 'Dana', 'Omar']
for idx, name in enumerate(names, start=1):
    cursor.execute(command, (idx, name))

# permanently written to the database file
conn.commit()

# Update, Delete, and Fetch
# Shows CRUD in one session: update a row, delete another, then read remaining rows.

# --> 2. Update
cursor.execute('UPDATE userinfo SET fname = ? WHERE user_id = ?', ('Omar', 1))

# --> 3. Delete
cursor.execute('DELETE FROM userinfo WHERE user_id = ?', (3, ))
conn.commit()

# --> 4. Read
cursor.execute('SELECT * FROM userinfo')
print(cursor.fetchall())

cursor.close()
conn.close()

# SQLite is ACID-compliant and supports transactions by default.
# The entire database resides in a single cross-platform file.
# Parameter substitution uses ? placeholders, not %s or f-strings.
