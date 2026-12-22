"""
Error Handling: 
    - Errors happen. Files might not exist, APIs might be down, users might enter invalid data.
    - Error handling lets your program deal with these problems gracefully instead of crashing.

* Where do errors come from?
    Errors you make as a programmer:
        1. Typos and syntax mistakes (VS Code shows yellow squiggly lines)
        2. Logic errors like dividing by zero (only show up when code runs) -> Run-Time Errors
        3. Using variables before defining them
        4. Calling methods that don’t exist
    
    Errors beyond your control:
        - User enters “abc” when you need a number
        - File gets deleted after your program starts
        - Internet connection drops during API call
        - External service returns unexpected data

* Type of Errors:
    1. Compile-time Error
        - Syntax Error
        ```
        # Missing colon
        if x > 5  # SyntaxError
            print("Big number")
        ```
    2. Run-time Error
        ```
        # Division by zero
        result = 10 / 0  # ZeroDivisionError

        # Variable doesn't exist
        print(score)  # NameError

        # Wrong type
        "hello" + 5  # TypeError
        ```

Unhandled runtime errors crash programs, frustrate users, and can leave files or network connections in an inconsistent state.
Mastering Python’s exception handling lets you build resilient scripts and services that report useful diagnostics, continue operating when possible, and always clean up resources.

Python separates normal control flow from error handling with the try statement.
    - Code inside the `try` block runs optimistically; if a runtime error—an exception—occurs, control jumps to the first `except` clause whose specified exception class matches.
    - If no error occurs, an optional `else` block runs, keeping success logic apart from failure logic. 
    - Regardless of success or failure, a `finally` block executes, making it the ideal place for cleanup such as closing files or releasing locks.

NOTE: Error messages are your friends! They tell you:
    What went wrong (error type)
    Where it happened (file and line number)
    Why it happened (error message)
Always read the full error message before trying to fix it.

"""
try:
    result = 10 / 0
except:
    print("Cannot divide by zero.")

try:
    with open('data.txt', 'r') as f:
        content = f.read()
finally:
    f.close()


# This keeps running even if file doesn't exist
try:
    with open('data.txt', 'r') as f:
        content = f.read()
except FileNotFoundError:
    print("Could not find data.txt")
    content = "default data"
print("Done!")  # Always reaches here

try:
    num = int(input("Enter a divisor: "))
    result = 10 / num
except ZeroDivisionError:
    print("Cannot divide by zero.")
except ValueError:
    print("Enter a Valid Number.")
else:
    print("Successful Operation: ", result)
finally:
    print("Closing the App...")

# Logs the problem locally but lets upstream code decide how to handle the failure.
import logging

def risky(path):
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError as e:
        logging.error("%s not found.", path)
        raise  # Propagate upward

risky("notes.txt")
