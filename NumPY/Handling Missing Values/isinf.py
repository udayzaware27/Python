# np.isinf(arr) is used to detect a infinite value

import numpy as np

arr = np.array([1, 2, np.inf, 4, -np.inf])

print(np.isinf(arr))