# df.shape --> gives tuple of no of rows and no of columns
# df.columns --> gives column names 

import pandas as pd

df = pd.read_json("Pandas/sample_Data.json")

print(f'shape: {df.shape}')
print(f'Columns: {df.columns}')