#convert 1d array into 2d or 3d

import numpy as np

arr = np.array([1,2,3,4,5,6])

reshaped_arr = arr.reshape(2,3)
print(reshaped_arr)