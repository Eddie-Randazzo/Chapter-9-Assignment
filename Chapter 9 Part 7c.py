# Matrix (list of lists in Python)
quantity = [
    [2, 4, 3, 6, 9],  
    [5, 8, 9, 3, 7],  
    [1, 4, 3, 2, 10]  
]

def reverse_row(matrix, num_rows, num_cols, row_number):
    """Reverses the elements of a specified row in a matrix (in-place modification)."""
    
    if 0 <= row_number < len(matrix):
    
        matrix[row_number].reverse()
        print(f"Successfully reversed Row {row_number}.")
    else:
        print(f"Error: Row number {row_number} is out of bounds.")

reverse_row(quantity, 3, 5, 1)

print("\nMatrix AFTER reversal of Row 1:")
for row in quantity:
    print(row)