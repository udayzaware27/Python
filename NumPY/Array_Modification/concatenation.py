#combine 2 arrays
#np.concantenate((arr1, arr2), axis=0)

import numpy as np

arr1 = np.array([10,20,30])
arr2 = np.array([40,50,60])

new_arr = np.concatenate((arr1, arr2), axis=0)
print(new_arr)

# arr1 = np.array([[10,20,30], [7,8,9]])
# arr2 = np.array([[40,50,60], [1,2,3]])

# new_arr = np.concatenate((arr1, arr2), axis=1)
# print(new_arr)
