import numpy as np

# #expanding single index
# prices = np.array([100,200,300])
# discount = 10 #Scaler a single value
# final_prices = prices - (prices * discount/100)
# print(final_prices)

# #matching dimentions
# matrix = np.array([[1,2,3], [4,5,6]])
# vector = np.array([10,20,30])
# result = matrix + vector
# print(result)

# incompatible shapes ---> gives error
matrix = np.array([[1,2,3], [4,5,6]])
vector = np.array([10,20])
result = matrix + vector
print(result)
