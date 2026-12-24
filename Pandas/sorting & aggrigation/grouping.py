import pandas as pd

data = {
    "ID" : [101,102,104,103,104,105],
    "Name" : ['Uday', 'Vinit', 'Krushna', 'Krushna', 'Rushi', 'Shranik'],
    "Age" : [21,23,21,21,19,23],
    "Salary" : [50000,48000,20000,43000,31000,65000]
}

df = pd.DataFrame(data)

#GROUP single column
print(df.groupby("Age")["Salary"].sum())

#GROUP multiple columns
print(df.groupby(["Age","Name"])["Salary"].count())