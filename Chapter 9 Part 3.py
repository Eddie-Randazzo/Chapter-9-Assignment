# Single function name 'add' handles different operations
def add(*args):
    """
    Simulates overloading by checking the number and type of arguments.
    Allows adding two or three numbers (int/float) or concatenating two strings.
    """
    
    
    if len(args) == 2 and all(isinstance(a, (int, float)) for a in args):
        print("Calling add for two numbers.")
        return args[0] + args[1]
    
    
    elif len(args) == 3 and all(isinstance(a, (int, float)) for a in args):
        print("Calling add for three numbers.")
        return args[0] + args[1] + args[2]

    
    elif len(args) == 2 and all(isinstance(a, str) for a in args):
        print("Calling add for two strings.")
        return args[0] + args[1]

    else:
        raise TypeError("Unsupported argument combination for function 'add'")

# Usage:
print(f"Sum 1 (two ints): {add(5, 10)}")        
print(f"Sum 2 (three floats): {add(1.0, 2.5, 3.5)}")
print(f"Sum 3 (two strings): {add('Hello', ' World')}")