import pandas as pd
df = pd.read_csv("PanadsPractice/sales.csv")
print(df)

##Exploring and understanding dataset
#display first five records
print(df.head())

#display last 5 records
print(df.tail())

#Check the number of rows and columns
print(df.shape)

#Understand the column datatypes and not-null values
print(df.info())

#Statistical summary of dataset
print(df.describe())

#find the unique category
print(df["Category"].unique())

#count the occurence of each unique category
print(df["Category:-"].value_counts())