
def double(x):
    """Strategy 1: Returns x * 2"""
    return x * 2

def add_five(x):
    """Strategy 2: Returns x + 5"""
    return x + 5

def transform_list(data_list, op_func):
    """
    Applies the given function 'op_func' (the parameter) to every element 
    in data_list, returning a new transformed list.
    """
    results = []
    for item in data_list:
        results.append(op_func(item))
    return results

# Main usage
numbers = [1, 2, 3, 4]

doubled_numbers = transform_list(numbers, double) 
print(f"Doubled: {doubled_numbers}") 

added_numbers = transform_list(numbers, add_five) 
print(f"Added Five: {added_numbers}")

squared_numbers = transform_list(numbers, lambda x: x * x) 
print(f"Squared (Lambda): {squared_numbers}")