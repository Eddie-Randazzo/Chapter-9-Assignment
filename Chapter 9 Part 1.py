# A function that computes and returns a value
def calculate_area(length, width):
    """Calculates the area of a rectangle."""
    area = length * width
    return area

# Usage: The return value is assigned to a variable
room_area = calculate_area(5, 10)
print(f"The area is: {room_area}") 

# A procedure that performs an action (prints) but doesn't return a meaningful value (returns None)
def greet(name):
    """Prints a greeting."""
    print(f"Hello, {name}!") 

# Usage: Called as a statement
greet("Alice")