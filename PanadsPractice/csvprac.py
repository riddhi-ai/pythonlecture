import pandas as pd
df = pd.read_csv("PanadsPractice/sales.csv")
print(df)

##Exploring and understanding dataset
#display first five records
print(df.head())

#Check the number of rows and columns
print(df.shape)

#Understand the column datatypes and not-null values
print(df.info())