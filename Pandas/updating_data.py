import pandas as pd

data = {
    "Name" : ['Uday', 'Vinit', 'Krushna', 'Rushi', 'Shranik'],
    "Age" : [21,23,24,19,31],
    "Salary" : [50000,48000,43000,31000,65000]
}

df = pd.DataFrame(data)
print(df)

#updating a specific value
df.loc[0, "Salary"] = 80000
print(df)

#updating multiple values
df["Salary"] *= 2
print(df)