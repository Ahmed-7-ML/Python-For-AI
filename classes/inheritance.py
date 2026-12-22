"""
- OOP Concept that avoids Repetition
- Inheritance lets you create new classes based on existing ones. 
- The new class (child) gets everything from the parent class, plus can add its own stuff.

Think of it like this:
    All dogs are animals (dogs inherit from animals)
    Dogs have everything animals have, plus dog-specific things

* Overriding Methods:
    - Child classes can change how parent methods work

* When to use inheritance:
    - You have an “is a” relationship (Dog is an Animal)
    - Child classes share most behavior with parent
    - You want to extend functionality, not replace it

* Don't use inheritance when:
    - Classes are only slightly related
    - You just want to reuse one or two methods
    - The relationship feels forced
"""

class Animal:
    """Parent Class"""
    def __init__(self, name: str) -> None:
        self.name = name
        self.is_pet = True
    
    def eat(self):
        return f"{self.name} is eating."
    
    def sleep(self):
        return f"{self.name} is sleeping."
    
    def make_sound(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    """Child Class"""
    def __init__(self, name: str, breed: str) -> None:
        super().__init__(name)  # Pass name to parent's __init__
        self.breed = breed
    
    def describe(self):
        return f"{self.name} is a {self.breed}"
    
    def make_sound(self):
        """Overrides parent method."""
        return f"{self.name} says woof!"

animal = Animal('Cat')
animal.name
animal.is_pet = True
animal.eat()
animal.sleep()
animal.make_sound()

# --------------------------------------------------

my_dog = Dog("Max", "Golden Retriever")

print(my_dog.name)
my_dog.is_pet = True
print(my_dog.is_pet)
print(my_dog.breed)

# Dog can do animal things (inherited)
print(my_dog.eat())
print(my_dog.sleep())

# Dog can also do dog things
print(my_dog.make_sound())
print(my_dog.describe())
# --------------------------------------------------

# * Real-world Example for AI Applications

# Parent Class
class BaseModel:
    def __init__(self, model_name: str) -> None:
        self.model_name = model_name
        self.is_loaded = False
    
    def load(self):
        print(f"Loading {self.model_name}...")
        self.is_loaded = True

# Child Class
class TextModel(BaseModel):
    def __init__(self, model_name: str, max_length: int) -> None:
        super().__init__(model_name)
        self.max_length = max_length
    
    def process_text(self, text: str):
        if not self.is_loaded:
            self.load()
        
        # Truncate if needed
        if len(text) > self.max_length:
            text = text[:self.max_length]
        return f"Processed: {text}"

model = TextModel(model_name='gpt-3.5-turbo', max_length=13)

result = model.process_text(text='Hello, world! - Admdmdlsdlslsmldls')
print(result)
