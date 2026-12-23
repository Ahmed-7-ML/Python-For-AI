"""
O = Open/Closed Principle:
    - Software entities (Classes, Modules, Functions, ...etc) should be:
        - Open for Extension      : Add new behavior.
        - Closed for Modification : Don't modify existing code.
    - You should be able to add new functionality without changing existing, tested code unnecessarily.

    - It uses Abstraction, Inheritance and Polymorphism

REFRENCE: https://www.youtube.com/watch?v=XADR7pkUgZk&list=PLwWuxCLlF_uevri_OpofVLXkRRFnZ7TSV&index=3
"""

from abc import ABC, abstractmethod

# * Shape System

# Helper class that provides a standard way to create an ABC using inheritance.
class Shape(ABC):
    
    @abstractmethod
    def draw(self):
        pass

class Rectangle(Shape):
    def __init__(self, weight: float, height: float) -> None:
        super().__init__()
        self.weight = weight
        self.height = height
    
    def draw(self):
        super().draw()
        print(f"Drawing Rectangle with weight = {self.weight} and height = {self.height}...")

class Square(Shape):
    def __init__(self, side: float) -> None:
        super().__init__()
        self.side = side

    def draw(self):
        super().draw()
        print(f"Drawing Square with side = {self.side}...")

class Triangle(Shape):
    def __init__(self, base: float, side_1: float, side_2: float) -> None:
        super().__init__()
        self.base = base
        self.side_1 = side_1
        self.side_2 = side_2
    
    def draw(self):
        super().draw()
        print(f"Drawing Triangle with Base = {self.base} and 1st side = {self.side_1} and 2nd side = {self.side_2}")


class ShapePainter:
    def draw_shape(self, shape: Shape):
        shape.draw()

square = Square(side=12)
rec = Rectangle(weight=12, height=10)
tri = Triangle(base = 4, side_1=3, side_2=5)

painter = ShapePainter()
painter.draw_shape(square)
painter.draw_shape(rec)
painter.draw_shape(tri)

# --------------------------------------------------------------------------------------------------------------------------------


# * Payment System

# ! Bad Example
'''
class PaymentProcessor:
    def process_payment(self, payment_type, amount):
        if payment_type == "credit_card":
            print(f"Processing {amount} via credit card")

        elif payment_type == "paypal":
            print(f"Processing {amount} via PayPal")

Now imagine you want to support:
- Bank transfer.
- Cryptocurrency.
- Apple Pay.
You have to keep modifying the existing class and adding more conditions.

This makes the code harder to maintain.
'''

# * Good Example

class Payment(ABC):
    @abstractmethod
    def process_payment(self):
        pass

class CreditCard(Payment):
    def __init__(self, amount: float) -> None:
        super().__init__()
        self.amount = amount
    
    def process_payment(self):
        super().process_payment()
        print(f"Processing {self.amount} via credit card")

class PayPal(Payment):
    def __init__(self, amount: float) -> None:
        super().__init__()
        self.amount = amount

    def process_payment(self):
        super().process_payment()
        print(f"Processing {self.amount} via Paypal")

class ApplePay(Payment):
    def __init__(self, amount: float) -> None:
        super().__init__()
        self.amount = amount
    
    def process_payment(self):
        super().process_payment()
        print(f"Processing {self.amount} via Apple pay")

class PaymentProcessor:
    def process_payment(self, payment_type: Payment):
        payment_type.process_payment()

cc = CreditCard(1000)
pp = PayPal(5000)
ap = ApplePay(2000)

payment_processor = PaymentProcessor()
payment_processor.process_payment(cc)
payment_processor.process_payment(pp)
payment_processor.process_payment(ap)
