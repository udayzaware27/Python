#divide array into multiple sub-arrays

import numpy as np

arr = np.array([10,20,30,40,50,60])
arr_2d = np.array([[1,2,3,8], [4,5,6,9]])

print(np.split(arr, 3)) # ---> split into equal parts
print(np.vsplit(arr_2d, 2)) # ---> split 2d array row-wise
print(np.hsplit(arr_2d, 2)) # ---> split 2d array column-wise
