import pandas as pd

data = {
    "ID" : [101,102,103,104,105],
    "Name" : ['Uday', 'Vinit', 'Krushna', 'Rushi', 'Shranik'],
    "Age" : [21,23,24,19,31],
    "Salary" : [50000,48000,43000,31000,65000]
}

df = pd.DataFrame(data)
print(df)

# #removing single column
# df.drop(columns = ["ID"], inplace=True)
# print(df)

#removing multiple columns
df.drop(columns = ["ID", "Age"], inplace=True)
print(df)

