import pandas as pd

df = pd.read_json("Pandas/sample_Data.json")
print(df.columns)

#select single column --> returns a series
print(df["category"])

#select multiple columns --> returns a dataframe
print(df[["name", "price"]])
