"""
File handling in Python enables programs to open, read, write, and append data stored in external files using the built-in open() interface.
Programs rarely live in isolation; they store logs, configuration, and user data in files. 

Python treats files as stream objects that you obtain with the open() function, supplying a filename and a mode that declares your intent—read, write, or append.
Once a file object is open, you interact with it through methods like read() for ingesting bytes or write() for emitting bytes, with the file pointer automatically advancing after each operation.
- Write and append modes create the file if it does not already exist, whereas read mode raises an error when the path is missing.
- Because operating-system resources are finite, you should always release the handle with close() or, more safely, use a context manager that closes the file automatically when the block exits.
"""

# 1. Reading an Entire File
# Context Manager (with clause): automatically closes the file after the content is loaded
with open('./poem.txt', 'r') as f:
    content = f.read()
print(content)

# 2. Writing to a New File (Overwriting)
# The 'w' mode creates report.txt or truncates it if it already exists.
with open('./report.txt', 'w') as f:
    f.write('Daily sales report\n')
    f.write('===================\n')

with open('./report.txt', 'r') as f:
    content = f.read()
print(content)

# 3. Appending multiple lines in a loop
with open('./report.txt', 'a') as f:
    for i in range(5):
        f.write(f'I love python {i}\n')

with open('./report.txt', 'r') as f:
    content = f.read()
print(content)

# open() defaults to text mode with UTF-8 encoding in Python 3.
# Using 'with open(...) as f' prevents forgotten close() calls.
# write() returns the number of characters written.
# Attempting to read from a file opened with 'w' raises io.UnsupportedOperation.
