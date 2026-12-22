import numpy as np

arr_1d = np.array([1,2,3])
arr_2d = np.array([[1,2,3],
                   [4,5,6]])
arr_3d = np.array([[[1,2], [3,4], [5,6], [7,8]]])

#checking shape of array
arr_shape = np.shape(arr_2d)
print(arr_shape)

#checking size of array
arr_size = np.size(arr_1d)
print(arr_size)

#checking no. of dimentions
arr1_ndim = np.ndim(arr_1d)
arr2_ndim = np.ndim(arr_2d)
arr3_ndim = np.ndim(arr_3d)
print(arr1_ndim)
print(arr2_ndim)
print(arr3_ndim)

#checking data type of array
arr_datatype = arr_3d.dtype
print(arr_datatype)

#change data type of array
print(arr_1d)
print(arr_1d.dtype)

float_arr = arr_1d.astype(float)
print(float_arr)
print(float_arr.dtype)