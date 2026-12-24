# create data frame using dictionary

import pandas as pd 

data = {
    "Name" : ['Uday','Vinit','Krushna','Rushi'],
    "Age" : [19,20,23,34]
}
df = pd.DataFrame(data)
print(df)

#save output file
df.to_csv("pandas/create Data Frame/output.csv", index=False)
df.to_excel("pandas/create Data Frame/output.xlsx", index=False)
df.to_json("pandas/create Data Frame/output.json", index=False)