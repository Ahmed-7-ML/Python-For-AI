"""
As your scripts grow, they become harder to read and maintain. The solution? 
> Split your code into functions and separate files.

* Benefits:
    - Reusable - Write once, use many times
    - Readable - Main script stays simple and clear
    - Testable - Easy to test individual functions
"""


def calculate_total(quantity: int, price: float) -> float:
    """Calculate total for a single item"""
    return quantity * price

def format_currency(amount: float) -> str:
    """Format number as currency"""
    return f"${amount:,.2f}"

# The :.2f in the format string rounds floating point numbers to 2 decimal places - perfect for displaying money!
