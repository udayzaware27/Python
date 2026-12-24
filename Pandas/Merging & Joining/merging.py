import pandas as pd

df_region1 = pd.DataFrame({
    "CustomerID" : [1,2,3],
    "Name" : ["Ram", "Om", "Shyam"]
})

df_region2 = pd.DataFrame({
    "CustomerID" : [1,2,4],
    "Age" : [21,25,30]
})

# # merge using INNER JOIN
# df_merged = pd.merge(df_region1, df_region2, on="CustomerID", how="inner")
# print(df_merged)

# # merge using OUTER JOIN
# df_merged = pd.merge(df_region1, df_region2, on="CustomerID", how="outer")
# print(df_merged)

# # merge using LEFT JOIN
# df_merged = pd.merge(df_region1, df_region2, on="CustomerID", how="left")
# print(df_merged)

# # merge using RIGHT JOIN
# df_merged = pd.merge(df_region1, df_region2, on="CustomerID", how="right")
# print(df_merged)

# merge using CROSS JOIN
df_merged = pd.merge(df_region1, df_region2, how="cross")
print(df_merged)