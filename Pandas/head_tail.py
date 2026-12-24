import pandas as pd

df = pd.read_json("Pandas/sample_Data.json")

#display first 5 rows
print(df.head())

#display last 5 rows
print(df.tail())