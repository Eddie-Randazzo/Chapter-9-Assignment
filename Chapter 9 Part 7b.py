# Array (list in Python) of sell prices
selling = [80, 50, 35, 65, 127, 77, 92, 85, 123, 90, 55, 124]

def find_extremes(arr):
    """Finds the largest, second largest, and smallest elements in an array."""
    size = len(arr)
    if size < 2:
        raise ValueError("Array must contain at least two elements.")

    sorted_arr = sorted(arr)
    
    smallest = sorted_arr[0]
    largest = sorted_arr[-1]
    second_largest = sorted_arr[-2]
        
    return (largest, second_largest, smallest)

largest, second_largest, smallest = find_extremes(selling)
print(f"Sell Prices: {selling}")
print(f"Largest: {largest}, Second Largest: {second_largest}, Smallest: {smallest}")