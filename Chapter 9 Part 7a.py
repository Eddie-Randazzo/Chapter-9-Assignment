# Array (list in Python) of stock prices
stock = [22.2, 22.7, 23.5, 22.8, 24.3, 25.6]

def calculate_stats(arr):
    """Calculates the sum and average (mean) of the elements in a list/array."""
    size = len(arr) 
    if size == 0:
        return (0, 0)
        
    total_sum = sum(arr)
    average = total_sum / size
    
    return (total_sum, average)

total_sum, avg = calculate_stats(stock)
print(f"Stock Prices: {stock}")
print(f"Total Sum: {total_sum:.2f}, Average Price: {avg:.2f}")