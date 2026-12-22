import numpy as np

# create array from python lists
arr = np.array([1,2,3,4,5])
print(arr)

#with default value as 0
zeroes_arr = np.zeros(3)
print(zeroes_arr)

#with default value as 1
ones_arr = np.ones((2,3))
print(ones_arr)

#with specific value
filled_arr = np.full((2,3), 9)
print(filled_arr)