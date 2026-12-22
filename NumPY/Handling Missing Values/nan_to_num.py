#np.nan_to_num(arr, nan=value) is used to replace a missing value

import numpy as np

arr = np.array([1, 2, np.nan, 4, np.nan])

#replace missing value with default value as zero
cleaned_arr = np.nan_to_num(arr) 
print(cleaned_arr)

#replace missing value with specific value
new_arr = np.nan_to_num(arr, nan=100) 
print(new_arr)