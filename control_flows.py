# Control flow : Make your programs smart with decisions
# input(prompt=''): Accept String Input from the User
# Explict Type Casting: Convert the datatype from one to another.
# EX: int() : convert the datatype into Integer.

# 1. if...elif...else
temperature = int(input("Enter the Today's Temperature: "))

if temperature > 30:
    print("It's very hot!")
elif temperature > 25:
    print("It's hot!")
elif temperature > 10:
    print("It's cold!")
else:
    print("It's too cold!")

# 2. match(expression)..case..case _
value = 2

match value:
    case 1:
        result = "1"
    case 2:
        result = "2"
    case _:  # case _ acts as the default if no other case matches.
        result = "unknown"

print(result)

# 3. Dictionary mapping lets us replace switch-case by
#       mapping keys to values or functions.
#       It makes the code shorter, cleaner, and easier to manage than long if-elif chains.

def one():
    return "1"

def two():
    return "2"

switcher = {
    1: one,
    2: two,
}

value = 2
# Adding () calls the chosen method.
result = switcher.get(value, lambda: "unknown")()
print(result)

# 4. Use Class Method
class Switch:
    def case_1(self):
        return "1"
    
    def case_2(self):
        return "2"
    
    def default(self):
        return "unknown"
    
    def switch(self, value):
        # getattr fetches method by name, default → self.default
        # Adding () calls the chosen method.
        return getattr(self, f"case_{value}", self.default)()

switcher = Switch()
print(switcher.switch(1))
# ----------------------------------------------------

# Loops: Repeat code multiple times
# Let you repeat code without writing it multiple times.
# Instead of copying and pasting, you tell Python to repeat the code for you.

for i in range(10, 21, 1):
    # (start= 10, stop= 21, step= 1) -> 21 is Exclusive
    # Loop from 10 to 20 with incremental step of 1
    print(f"Idx: {i}, ", end=' ')

# Defaults: 
#   - start = 0
#   - stop = length of container (string, list, tuple, ...etc)
#   - step = 1

# Count by 2s
for i in range(0, 10, 2):
    print(i)

# Loop through Text
for letter in "Python":
    print(letter.swapcase())

# Loop through Lists
colors = ["red", "blue", "green"]
for color in colors:
    print(f"I like {color}")

# A while loop continues as long as a condition is true:
count = 0
while count < 5:
    print(f"Count is {count}")
    count = count + 1  # Increase count by 1

# Always make sure your while loop will eventually stop! If you forget to update the variable, it will run forever. (Infinite Loop)
