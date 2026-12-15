#Basic Operations on dataframe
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

#add a new column
df["Total"]=df["Python"]+df["DSA"]+df["ADBMS"]+df["NT"]
print(df)
print(df.shape)

#calculate average
df["Average"]=df[["Python","DSA","ADBMS","NT"]].mean(axis=1)
print(df)

#Rename a column
df.rename(columns={"NT":"Net Tech"},inplace=True)
print(df)

#Rename a column
df.drop(columns=["Average"],inplace=True)
print(df)

