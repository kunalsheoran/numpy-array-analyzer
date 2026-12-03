
import numpy as np

# Read the number of elements
n = int(input())

# Read the integers
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Display maximum and minimum
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# Calculate and display mean
print("Mean: {:.2f}".format(np.mean(arr)))

# Display elements at indices 1, 3, 5, ...
print("Elements at indices 1, 3, 5, ...:", arr[1::2])

# Add 5 to every element using vectorization
new_arr = arr + 5

print("Array after adding 5:", new_arr)
