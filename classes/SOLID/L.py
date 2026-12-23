"""
L = Liskov Substitution
    - Objects of a superclass should be replaceable with objects of its subclasses without changing the correctness of the application.
    - If class B inherits from class A, you should be able to use B wherever A is expected without unexpected behavior.


REFRENCE: https://www.youtube.com/watch?v=pUneavp1gEA&list=PLwWuxCLlF_uevri_OpofVLXkRRFnZ7TSV&index=4

"""

# ! Bad Example

"""
class Bird:
    def fly(self):
        print("Flying...")

class Sparrow(Bird):
    pass

class Penguin(Bird):
    def fly(self):
        raise Exception("Penguins cannot fly!")

def make_bird_fly(bird: Bird):
    bird.fly()


make_bird_fly(Sparrow())  # Works
make_bird_fly(Penguin())  # Exception!

# The Penguin class inherits from Bird, but it cannot fulfill the behavior promised by the parent class.

"""

# * Good Example

from abc import ABC, abstractmethod


class Bird(ABC):
    @abstractmethod
    def eat(self):
        pass


class FlyingBird(Bird):
    @abstractmethod
    def fly(self):
        pass


class Sparrow(FlyingBird):
    def eat(self):
        print("Sparrow is eating")

    def fly(self):
        print("Sparrow is flying")


class Penguin(Bird):
    def eat(self):
        print("Penguin is eating")


def make_bird_fly(bird: FlyingBird):
    bird.fly()


make_bird_fly(Sparrow())  # Works
# make_bird_fly(Penguin())  # "Penguin" is not assignable to "FlyingBird"
