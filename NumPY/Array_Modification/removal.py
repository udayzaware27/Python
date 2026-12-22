# delete elements from the array

import numpy as np

arr = np.array([10,20,30,40,50,60])
print(arr)

#remove element from 1D array
new_arr1 = np.delete(arr, 1, axis=None)
print(new_arr1)


arr_2d = np.array([[1,2], [3,4], [5,6]])
print(arr_2d)

#remove row from  2D array
new_arr2 = np.delete(arr_2d, 1, axis=0)
print(new_arr2)

#remove column from 2D array
new_arr3 = np.delete(arr_2d, 1, axis=1 )
print(new_arr3)