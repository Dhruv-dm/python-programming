import numpy as np

# Basic Question 1:
# Create a NumPy array of integers from 1 to 20.

array1 = np.arange(1, 21)
print("Array from 1 to 20:", array1)

# Basic Question 2:
# Create a 4x4 array with values ranging from 0 to 15 and print it.

array2 = np.arange(16).reshape(4, 4)
print("4x4 Array with values from 0 to 15:\n", array2)

# Basic Question 3:
# Find the maximum value in a 3x3 random array and its index.

random_array = np.random.random((3, 3))
max_value = np.max(random_array)
max_index = np.unravel_index(np.argmax(random_array), random_array.shape)
print("3x3 Random Array:\n", random_array)
print("Maximum Value:", max_value, "at Index:", max_index)

# Basic Question 4:
# Compute and print the dot product of two 1D arrays: [1, 2, 3] and [4, 5, 6].

array3 = np.array([1, 2, 3])
array4 = np.array([4, 5, 6])
dot_product = np.dot(array3, array4)
print("Dot Product:", dot_product)

# Basic Question 5:
# Create a 5x5 matrix with 1s on the border and 0s inside.

border_matrix = np.ones((5, 5))
border_matrix[1:-1, 1:-1] = 0
print("5x5 Border Matrix:\n", border_matrix)

# Advanced Question 6:
# Normalize a random 5x5 matrix (subtract the mean and divide by the standard deviation).

random_matrix = np.random.rand(5, 5)
mean = np.mean(random_matrix)
std_dev = np.std(random_matrix)
normalized_matrix = (random_matrix - mean) / std_dev
print("Normalized 5x5 Matrix:\n", normalized_matrix)

# Advanced Question 7:
# Create a 10x10 array with random values and compute the sum of all the elements.

large_random_array = np.random.rand(10, 10)
total_sum = np.sum(large_random_array)
print("Sum of all elements in the 10x10 array:", total_sum)

# Advanced Question 8:
# How do you find the common values between two arrays?

array5 = np.array([1, 2, 3, 4, 5])
array6 = np.array([4, 5, 6, 7, 8])
common_values = np.intersect1d(array5, array6)
print("Common values between arrays:", common_values)

# Advanced Question 9:
# Create a random vector of size 10 and replace the maximum value with 0.

random_vector = np.random.rand(10)
random_vector[np.argmax(random_vector)] = 0
print("Random vector with the maximum value replaced by 0:\n", random_vector)

# Advanced Question 10:
# Given a 2D array, swap the first and last rows and print the result.

matrix3 = np.arange(1, 17).reshape(4, 4)
matrix3[[0, -1]] = matrix3[[-1, 0]]
print("Matrix with swapped first and last rows:\n", matrix3)
