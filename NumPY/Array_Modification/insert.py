#insert element at a specific position
#np.insert(arr, index, value, axis)

import numpy as np

#insert into flatten array
arr = np.array([10,20,30,40,50,60])
print(arr)
new_arr = np.insert(arr, 1, 100, axis=None)
print(new_arr)

#insert into 2d array row wise
arr_2d = np.array([[1,2],[3,4]])
print(arr_2d)
row_arr = np.insert(arr_2d, 1, [5,6], axis=0)
print(row_arr)

#insert into 2d array column wise
column_arr = np.insert(arr_2d, 1, [5,6], axis=1)
print(column_arr)