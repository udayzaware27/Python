# used to convert muldi dimentional array into 1D array
# .ravel() --> creates view
# .flatten() --> creates copy

import numpy as np

arr = np.array([[1,2,3],
                [4,5,6]])

print(arr.ravel())
print(arr.flatten())