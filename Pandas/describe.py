#display descriptive statistics of numerical columns

import pandas as pd

df = pd.read_json("Pandas/sample_Data.json")

print(df.describe())