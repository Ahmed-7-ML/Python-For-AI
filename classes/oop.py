"""
OOP = Object-Oriented Programming
    - It is a way to organize the code by grouping related data and functions together.
    - Instead of having separate variables and functions scattered around -> You bundle them into objects.

* OOP 4 Pillars:
    1. Encapsulation:
        - Bundles data and methods inside one unit (class).
        - Restricts direct access to internal state.
    2. Abstraction:
        - Hides internal complexity behind a clean interface.
    3. Inheritance:
        - Child/Subclass reuse fields and methods from a parent/super class in a `is-a` relationship.
    4. Polymorphism:
        - Lets different types respond to the same method call in their own way. 

Class : Bluprint for Creating Objects:
    - Defines the:
        1. Attributes: What data the objects store
        2. Methods: What the objects can do

In the context of AI, classes specifically help you:
    Build clean interfaces to APIs
    Manage complex data pipelines
    Create reusable components
    Organize stateful operations

NOTE: class names use PascalCase
NOTE: __init__ runs when you create a new object
NOTE: self keyword: refer to the current object itself.
    - It’s how an object keeps track of its own data
NOTE: Dunder (Magic) Method: Starts ith double underscores and ends with those ones like __init__
NOTE: When defining methods in a class, you always include self as the first parameter. 
    - But when calling the method, you don’t pass it - Python does that automatically!
NOTE: Always use clear, descriptive names for your classes. 
    - In Python, class names use PascalCase (like TextProcessor or DataLoader),
    - while variable names use snake_case (like text_processor or data_loader).

* Process of Class Creation
    1. Define the class: Create a blueprint with `class` keyword.
    2. Add `__init__(self, )` Method: Setup initial data when objects are created.
    3. Create instances (objects): Make actual objects (blueprint implementations) from your class.
    4. Access the Data and Do Behavior: Use Attributes & Methods (Functions).

* Class vs. Instance/Object:
    - Class: The bluebrint (like a recipe)
    - Object:/Instance: What you create from the class (like a cake from the recipe)

* Attribute: Variable that belong to an object
* Attribute Types:
    1. Instance Attribute(unique to each object)
        - Object-level
    2. Class Attribute(Shared by all objects)
        - Class-level

* Methods: adding behavior
    - Functions that belong to a class. 
    - They always have self as the first parameter, but you don’t pass it when calling
"""

class OpenAIClient:
    # Class Attributes
    version: str = "1.0.0"
    max_retries = 3
    
    def __init__(self, model: str, api_key: str):
        # Instance Attributes
        self.model = model
        self._api_key = api_key         # Private (Non-Public)
        self.base_url = "https: // api.openai.com"
    
    # Behaviors
    def generate_response(self, prompt: str):
        # Process prompt...
        return ...

client = OpenAIClient(model = "gpt-3.5-turbo", api_key='sk-.....')

# Access Attributes & Behaviors
client.model
client.base_url
# client._api_key  # AttributeError: 'OpenAIClient' object has no attribute '_api_key'

client.generate_response('Hi')
# ---------------------------------------------------------------------------------------------------------

class Dog:
    def __init__(self, name: str, breed: str) -> None:
        """Initialize objects"""
        self.name = name
        self.breed = breed

# Create dog objects - using positional arguments
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "Beagle")

# Or with named arguments (clearer)
dog3 = Dog(name="Charlie", breed="Poodle")

print(dog1.name)
print(dog1.breed)

print(dog2.name)
print(dog2.breed)

print(dog3.name)
print(dog3.breed)
# ---------------------------------------------------------------------------------------------------------

# * Real-World Example: Configuration

class APIConfig:
    def __init__(self, api_key: str, model: str ='openai/gpt-oss-20b', max_tokens: int =100) -> None:
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = 'https://api.groq.com/openai/v1/chat/completions'

# Create different configurations
# Using positional for required arg, named for optional
dev_config = APIConfig("sk-dev-key", max_tokens=50)

# Using all named arguments (clearest)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# Access the configuration
print(dev_config.model)
print(prod_config.model)
print(prod_config.max_tokens)
# ---------------------------------------------------------------------------------------------------------

# * Methods and Attributes

class DataValidator:
    def __init__(self) -> None:
        self.errors = []
    
    def validate_email(self, email: str) -> bool:
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True
    
    def validate_age(self, age: int) -> bool:
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True
    
    def get_errors(self) -> list:
        return self.errors

# Use the validator
validator = DataValidator()

# Notice: we don't pass self, just the email and age.
validator.validate_age(age=200)
validator.validate_email("bad-email")

validator.get_errors()

# Python automatically passes the validator object as self. You only provide the other arguments.
DataValidator.validate_email(validator, "bad-email")
