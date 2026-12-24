import pandas as pd

data = {
    "Name" : ['Uday', 'Vinit', 'Krushna', None, 'Shranik'],
    "Age" : [21,None,24,19,31],
    "Salary" : [None,48000,43000,None,65000]
}

df = pd.DataFrame(data)
print(df)

#detect missing values
print(df.isnull())

#geting count of missing values
print(df.isnull().sum())