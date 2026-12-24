import pandas as pd

df_region1 = pd.DataFrame({
    "CustomerID" : [1,2],
    "Name" : ["Ram", "Om"]
})

df_region2 = pd.DataFrame({
    "CustomerID" : [3,4],
    "Name" : ["Sundar", "Shyam"]
})

# Combine Vertically
print("Combine Vertically")
df_v_concatination = pd.concat([df_region1,df_region2], axis = 0, ignore_index=True)
print(df_v_concatination)

# Combine Horizontally
print("Combine Horizontally")
df_h_concatination = pd.concat([df_region1,df_region2], axis = 1, ignore_index=True)
print(df_h_concatination)