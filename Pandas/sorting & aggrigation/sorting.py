import pandas as pd

data = {
    "ID" : [101,102,103,104,105],
    "Name" : ['Uday', 'Vinit', 'Krushna', 'Rushi', 'Shranik'],
    "Age" : [21,23,24,19,31],
    "Salary" : [50000,48000,43000,31000,65000]
}

df = pd.DataFrame(data)

#SORT single column
df.sort_values(by="Age", ascending=False, inplace=True)
print(df)

#SORT multiple columns
df.sort_values(by=["Age", "Salary"], ascending=[True,False], inplace=True)
print(df)
