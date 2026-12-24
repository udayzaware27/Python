import pandas as pd

data = {
    "Name" : ['Uday', 'Vinit', 'Krushna', 'Rushi', 'Shranik'],
    "Age" : [21,23,24,19,31],
    "Salary" : [50000,48000,43000,31000,65000]
}

df = pd.DataFrame(data)
print(df)

#adding column using direct ASSIGNMENT
df["Bonus"] = df["Salary"] * 0.1
print(df)

#adding column at PRECISE LOCATION
df.insert(0, "ID", [101,102,103,104,105])
print(df)