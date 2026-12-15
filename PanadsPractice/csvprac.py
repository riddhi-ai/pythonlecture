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
print(df["Category"].value_counts())

#filtering and sorting
expensive_product=df[df["Price"]>100]
print(expensive_product)

#filtering the data based on multiple conditions
result=df[
       (df["Category"]=="Electronics") & (df["Price"]>100)
       ]
print(result)

#sort the products by price
sorted_df = df.sort_values(
    by="Price",
    ascending=False
)
print(sorted_df)

# #Sort based on multiple column
# sort_df=df.sort_values[
#     by=[Category Price]
# ]

##Handling missing values and duplicate values
data={
    "Name":["Rohan","Harshita","Chitra","Rohan","Ameya","Chitra"],
    "Marks":[45,87,90,59,91,74],
    "Attendance":[72,56,None,85,72,None]
}
df=pd.DataFrame(data)
print(df)

#Identify missing values
print(df.isnull())

#Count missing values column wise
print(df.isnull().sum())

#remove records containing missing values
clean_df = df.dropna()
print(clean_df)

#Fill missing values
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
print(df)

#Identify duplicate values
print(df.duplicated())

# Identify duplicate names
print(df.duplicated(subset=["Name"]))

#Remove duplicate
df=df.drop_duplicates()
print(df)

df = df.drop_duplicates(subset=["Name"])
print(df)


# df["Revenue"]=df[Quantity]*df["Price"]
# print(df)