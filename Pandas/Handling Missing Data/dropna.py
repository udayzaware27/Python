import pandas as pd

data = {
    "Name" : ['Uday', 'Vinit', 'Krushna', None, 'Shranik'],
    "Age" : [21,17,24,19,31],
    "Salary" : [None,48000,43000,None,65000]
}

df = pd.DataFrame(data)
print(df)

#remove missing values row
df.dropna(axis=0, inplace=True)
print(df)

# #remove missing values column
# df.dropna(axis=1, inplace=True)
# print(df)