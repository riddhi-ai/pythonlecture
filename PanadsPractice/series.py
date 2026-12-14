#creating series with custom index
import pandas as pd
marks=pd.Series([78,82,72,98],
                index=["Neha","Rohit","Swara","Reva"]
                )

print(marks)

#Accesing series elements
print(marks["Neha"])

#Series Operations
print(marks.mean())
print(marks.max())
print(marks.min())
print(marks.sum())