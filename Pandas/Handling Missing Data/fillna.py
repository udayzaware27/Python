import pandas as pd

data = {
    "Name" : ['Uday', 'Vinit', 'Krushna', 'Rushi', 'Shranik'],
    "Age" : [21,None,24,19,31],
    "Salary" : [None,48000,43000,None,65000]
}

df = pd.DataFrame(data)
print(df)

# #filling using a default value
# df.fillna(0, inplace=True)
# print(df)

#filling using a calculated field
df["Age"] = df["Age"].fillna(df["Age"].mean())
print(df)