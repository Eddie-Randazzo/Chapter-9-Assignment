def id_generator():
    """A coroutine (generator) that yields sequential IDs."""
    id_count = 100
    print("Coroutine: Starting ID sequence...")
    
   
    yield id_count
    
    id_count += 1
    print("Coroutine: Resuming to generate next ID...")
  
    yield id_count
    
    id_count += 1
    print("Coroutine: Resuming for final ID...")
    
    yield id_count

# Create the coroutine object
gen = id_generator()

print(f"Generated ID 1: {next(gen)}") 
print(f"Generated ID 2: {next(gen)}")
print(f"Generated ID 3: {next(gen)}") 
