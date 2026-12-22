# Data structures: Store multiple values together
# Think of data structures as containers:
#   - Lists: Like a shopping list
#       - ordered items, changeable/mutable collections
#   - Dictionaries: Like a phone book(name > number) 
#       - Key-Value Pairs for Fast Lookup
#   - Tuples: Like coordinates(fixed values) 
#       - ordered items, unchangeable/immutable collections for hashability
#   - Sets: Like a bag of unique items
#       - Unique Values Only.

# Python counts from 0, not 1! The first item in any collection is at position 0, the second at position 1, and so on.
# This is called “zero-based indexing”.

# ------------------------------------------------------------------------------------------------------------------------------

# 1. Lists: use square brackets [] and items are separated by commas.
#           You can mix different data types in the same list!

age = 23
l1 = [1, 2, 3]

empty_list = [] # Empty List

# We can plug any datatype value
my_list = [1, "One", True, 3.14, age, l1]

print(my_list)

# 1. Accessing List (+ve indexing) and (-ve indexing)
print(my_list[0])   # 1st Item
print(my_list[1])   # 2nd Item

# Last Item Access
print(my_list[-1])
print(my_list[len(my_list) - 1])

print(my_list[-2])  # second to last

# 2D-Indexing
print(my_list[-1][0])
print(my_list[-1][1])
print(my_list[-1][-1])

# 2. Slicing [Start: Stop: Step]
# Defaults:
#       - Start = 0
#       - Stop = End of the Container
#       - Step = 1

print(my_list[: 3])     # Select items with indices (0, 1, 2) & 3 is excluded.
print(my_list[1: 4: 2])
print(my_list[1: ])

# 3. Lists are mutable - you can change them:
fruits = ["apple", "banana", "orange"]

# Add new items
fruits.append("grapes")     # Add to end
fruits.insert(1, "kiwi")    # Insert at position

# Remove items
fruits.remove("banana")     # Remove by value
last = fruits.pop()         # Remove by Index and Returns the value -> By default it removes and returns the last value.

del fruits[0]               # Remove by index

print(fruits)

numbers = [3, 1, 4, 1, 5, 9]

# Information
print(len(numbers))         # 6 (length)
print(numbers.count(1))     # 2 (count occurrences)
print(numbers.index(4))     # 2 (find position)

numbers.sort()  # Sort in place (ascending by default)
print(numbers)

numbers.sort(reverse=True)  # Sort in Descending Order
print(numbers)

numbers = [10, -12, 100, 123, 2]
numbers.reverse()       # Flip the List Items
print(numbers)

# Copy a list (Independent)
new_list = numbers.copy()
numbers[0] = -100
print(numbers)
print(new_list)

# Shallow Copy
list1 = my_list
my_list[0] = -100
print(my_list)
print(list1)

fruits = ["apple", "banana", "orange"]

# Check if item exists
if "apple" in fruits:
    print("Found apple!")

# Check if list is empty
if fruits:
    print("List has items")
else:
    print("List is empty")

# Extend another list items into the original list -> .extend(list2)
list1 = [1, 2, 3]
list2 = [4, 5, 6]

list1.extend(list2)
list1

# Append : Add the list as one item
list1 = [1, 2, 3]
list2 = [4, 5, 6]

list1.append(list2)
list1

# Clear: Delete items of the list but the list itself is still exist
list1.clear()
# ------------------------------------------------------------------------------------------------------------------------------

# 2. Tuples: Work with immutable sequences
#       Ordered  but Immutable
#       Tuples are like lists, but they can’t be changed once created.
#       They’re immutable(unchangeable) sequences.
# Use tuples for data that shouldn’t change:
# Coordinates(x, y)
# RGB colors(255, 0, 0)
# Database records
# Function return values

# Empty Tuple
empty_tuple = ()

# Tuple with Items
point = (3, 5)
color_rgb = (255, 0, 0)

# ! NOTE: Integer: x = 42, Tuple: t = (42, ) OR 42, 
# * A single-item tuple needs a comma: (42,) not (42). Without the comma, Python thinks it’s just parentheses around a number!

t1 = 42,
t2 = (42, )
print(type(t1))
print(type(t1))

n1 = (42)
n2 = 42
print(type(n1))
print(type(n2))

# Accessing Items using Indexing (+ve, -ve)
point = (3, 5)

print(f"X-Axis: {point[0]}")
print(f"Y-Axis: {point[-1]}")

# Slicing [Start: Stop: Step]
color_rgb[1:]

# ! IMPORTANT: Tuple Unpacking
x, y = point 
# Here, x= 3 & y= 5

print(f"X-Axis: {x}")
print(f"Y-Axis: {y}")

# Swap variables
x, y = y, x
print(f"New X: {x}")
print(f"New Y: {y}")

# Wrong - tuples are immutable
point = (3, 5)
point[0] = 4  # TypeError!

# Right - create a new tuple
point = (4, point[1])

# Or convert to list, modify, convert back
temp = list(point)
temp[0] = -2
point = tuple(temp)
# ------------------------------------------------------------------------------------------------------------------------------

# 3. Dictionaries: store data in key-value pairs. 
# Think of them like a real dictionary where you look up a word(key) to find its definition(value).
# Keys: must be Immutable (Tuple, Int, Float, String)
empty_dict = {}

person = {
    'name': 'ahmed',
    'age': 23,
    'is_student': False,
    'city': 'cairo',
    'gpa': 3.71
}

# Use the keys to lookup the values
print(f"Name: {person['name']}")
print(f"Age: {person.get('age')}")
print(f"Is Student ?: {person['is_student']}")
print(f"City: {person['city']}")
print(f"GPA: {person['gpa']}")
# Safer with .get()
print(f"Job: {person.get('job', 'unknown')}")

# Another way to create the dictionary
scores = dict(math=95, english=99, arabic=100)
print(scores)

# Changing the dicionary items

# 1. Add / Update
person['job'] = 'AI/ML Engineer'
person['name'] = 'Ahmed Akram'
person['email'] = 'ahmed@gmail.com'

# 2. Remove
del person['email']      # Remove by Key
age = person.pop('age')  # Remove and Returns
person.clear()           # Remove all items

# 3. Update multiple values
person.update({"age": 31, "job": "Engineer"})

# Dictionary Methods:
person = {"name": "Alice", "age": 30, "city": "New York"}

print(f"Keys: {person.keys()}")
print(f"Values: {person.values()}")
print(f"Key-Value Pair: {person.items()}")

# Check if key exists
if "name" in person:
    print("Name found!")

# Nested Dictionaries: Dictionary of dictionaries
students = {
    "alice": {"age": 20, "grade": "A"},
    "bob": {"age": 21, "grade": "B"},
    "charlie": {"age": 19, "grade": "A"}
}

# Access nested data
print(students["alice"]["grade"])  # "A"
# ------------------------------------------------------------------------------------------------------------------------------

# 4. Sets: Not-Ordered Collections that only store unique values.
# They automatically remove duplicates.

# Empty Set
empty_set = set()  # NOT {} - that's a dict!

numbers = {1, 2, 3, 4, 5, 2, 3, 4}
print(numbers)
print(len(numbers)) # 5 not 8 -> as it automatically removes the duplicates

# Add Items
colors = {"red", "blue"}
colors.add("green")
colors.add("red") # It will be added then removed as it is a duplicate

# Remove Items
colors.remove("blue")   # Raise an Error if value not found
colors.discard("yellow") # No Error if not found


# Check membership
if "red" in colors:
    print("Red is available")


# Remove Duplicates
names = ["Alice", "Bob", "Alice", "Charlie", "Bob"]
unique_names = set(names)
print(unique_names)  # ['Alice', 'Bob', 'Charlie']

# Fast Membership Testing
allowed_users = {"alice", "bob", "charlie"}

if "alice" in allowed_users:  # Very fast!
    print("Access granted")

set1 = {1, 2, 3, 4, 5}
set2 = {1, 3, 5, 6, 7}

print(f"Union | : {set1.union(set2)}")
print(f"Intersection & : {set1.intersection(set2)}")
print(f"Difference -: {set1.difference(set2)}")
print(f"Symmetric Difference -: {set1.symmetric_difference(set2)}")

# Find Difference and Update in place
set1.difference_update(set2)
print(set1)

# Find Difference and Update in place
set1.symmetric_difference_update(set2)
print(set1)

# Find Intersection and Update in place
set1.intersection_update(set2)
print(set1)

# The update() method updates the current set, by adding items from another set (or any other iterable).
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

x.update(y)

# set1.update(set2) == set1 |= set2
x |= y
# ------------------------------------------------------------------------------------------------------------------------------
