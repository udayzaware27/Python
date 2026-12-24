'''
1- display no of rows and columns
2- column names
3- datatypes
4- non null counts
5- memory usage
'''

import pandas as pd

df = pd.read_json("Pandas/sample_Data.json")

#understand the data
print(df.info())