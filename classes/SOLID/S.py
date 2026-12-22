"""
REFRENCE: https://www.youtube.com/watch?v=KF1bCE2t8Rw&list=PLwWuxCLlF_uevri_OpofVLXkRRFnZ7TSV&index=2

* SOLID Principles:
    - Acronym representing 5 software design principles to help developers write: maintainable, extensible, reusable, testable code
*    - 5 software design principles:
        1. S = Single Responsibility
            - One class -> One responsibility
        2. O = Open/Closed
            - Open for extension and closed for modification
        3. L = Liskov Substition
            - Subclasses must be substitutable for parents
        4. I = Interface segregation
            - Small, specific interfaces
        5. D = Dependency inversion
            - Depend on abstractions, not concretions
            - High-level modules should not depend on low-level modules. Both should depend on abstractions.
            - Reduces Tight Coupling

* Coupling: Software Design and Object-oriented programming concept
    - describe the degree of dependency between 2 or more software modules or classes.
        > How much does one class depend on another class to perform its job?
    
Tight Coupling (Strong): 
    - High Dependency.
    - Classes strongly depend on specific implementations.
    - When 2 classes depend on each other.
        - This means changing one class might require changing other classes that depend on it.
    
Loose Coupling (Weak):
    - Low Dependency
    - Classes depend on abstractions and communicate through defined contracts.
        - Each class can work independently as long as the other class respects the expected contract.
    - When 2 classes doesnot depend on each other

NOTE: The general software engineering goal is to reduce unnecessary coupling while maintaining appropriate relationships between components.

Dependency Injection:
    - Technique for providing an object with its dependencies from outside rather than allowing it to create those dependencies itself.
    - 3 Common Forms:
        Constructor Injection	Pass dependencies through __init__()
        Setter Injection	Pass dependencies through a setter method
        Method Injection	Pass dependencies directly to a method

---------------------------------------------------------------------------------------------------------------------------------------------
* S = Single Responsibility Principle: Class should have only one reaason to change (one primary responsibility)
* Advantages:
    1. Easy Testing.
    2. Loose Coupling.
    3. Easy to understand and Debug.
    4. Organized code.

`Divide and Conquer`
"""

# ! Bad Example
class Order1:
    def __init__(self, items):
        self.items = items

    def calculate_total(self):
        return sum(item["price"] for item in self.items)

    def save_to_database(self):
        print("Saving order to database...")

    def send_email(self):
        print("Sending confirmation email...")

# * Good Example
class Order:
    """Business logic and calculations"""

    def __init__(self, items) -> None:
        self.items = items

    def calculate_total(self):
        return sum(item['price'] for item in self.items)

class OrderRepository:
    """Database persistence"""

    def save_to_database(self):
        print("Saving order to database...")

class EmailService:
    """Notifications"""

    def send_email(self, order):
        print("Sending confirmation email...")

# ------------------------------------------------------------------------------------------------------------------------

class Invoice:
    def __init__(self, qunatity: int, discount_rate: float, tax_rate: float) -> None:
        self.qunatity = qunatity
        self.discount_rate = discount_rate
        self.tax_rate = tax_rate

    def calculate_total(self):
        return self.qunatity + self.discount_rate + self.tax_rate

class InvoiceDisplay:
    def __init__(self, invoice: Invoice) -> None:
        self.invoice = invoice

    def print_details(self):
        print("--- Invoice Details ---")
        print(f"Quantity: {self.invoice.qunatity}")
        print(f"Discount Rate: {self.invoice.discount_rate}")
        print(f"Tax Rate: {self.invoice.tax_rate}")
        print(f"Total: {self.invoice.calculate_total()}")

class InvoiceRepository:
    def __init__(self, invoice: Invoice) -> None:
        self.invoice = invoice

    def save_to_db(self):
        print("Saving to db...")
