import pandas as pd

df = pd.read_json("Pandas/sample_Data.json")
print(df.columns)

# filter based on single condition
print(df[df["category"]=="Home & Kitchen"])

#filter based on multiple conditions
print(df[(df["category"]=="Home & Kitchen") & (df["price"]>600)])

#filter based on any one condition is TRUE from multiple conditions
print(df[(df["category"]=="Home & Kitchen") | (df["price"]>1200)])