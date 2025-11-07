# This single function works with any type that supports the '>' operator
def get_maximum(a, b):
    """
    A generic function that returns the greater of two values,
    regardless of whether they are numbers, strings, or custom objects.
    """
    if a > b:
        return a
    return b

max_int = get_maximum(10, 20)
print(f"Max Int: {max_int}") # Output: 20

max_str = get_maximum("apple", "banana")
print(f"Max String: {max_str}") # Output: banana

# Regular function restricted to integers
def get_maximum_int(a: int, b: int) -> int:
    if a > b:
        return a
    return b
    
