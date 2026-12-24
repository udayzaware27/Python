import pandas as pd

data = {
    "Time" : [1,2,3,4,5],
    "Value" : [10,None,30,None,50]
}

df = pd.DataFrame(data)
print(df)

#interpolation ---> fill estimated value insted of missing value
df.interpolate(method="linear", axis=0, inplace=True)
print(df)