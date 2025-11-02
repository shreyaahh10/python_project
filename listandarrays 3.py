import numpy as np

numbers = [55, 20, 65, 2, 89]

# Convert to NumPy array
arr = np.array(numbers)

# Calculations
print(f"Mean: {np.mean(arr)}")
print(f"Median: {np.median(arr)}")
print(f"Standard Deviation: {np.std(arr)}")