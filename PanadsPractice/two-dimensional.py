import pandas as pd
data = {
    "Name":["Neha","Rohit","Swara","Reva"],
    "Python":[23 ,43, 23, 53],
    "DSA":[34,53,21,78],
    "ADBMS":[78,89,21,9],
    "NT":[34,89,81,70]
}

df=pd.DataFrame(data)
print(df)

#understand dataframe properties
print(df.shape)
print(df.columns)
print(df.index)
print(df.size)
print(df.dtypes)

#accessing rows and columns
print(df["Name"])

#Select multiple columns
print(df[["Name","Python","DSA"]])

#Selcting rows
print(df.loc[0])

#Multiple rows
print(df.loc[3])
print(df.loc[1:3])
print(df.loc[1:2])
print(df.loc[0,"Python"]) # only python marks will be shown of index 0

