import pandas as pd

df = pd.read_csv("PanadsPractice/sales.csv")
print(df)


# 1. Create category based on price

df["Price_Category"] = df["Price"].apply(
    lambda x: "Premium" if x > 100
    else "Medium" if x >= 30
    else "Budget"
)

print(df[["Product", "Price", "Price_Category"]])


# 2. Apply flat 10% discount

df["Discount"] = df["Price"] * 0.10
df["Disc_Price"] = df["Price"] - df["Discount"]

print(df[[
    "Product",
    "Price",
    "Discount",
    "Disc_Price"
]])


# 3. Apply category-specific discount

disc_rates = {
    "Electronics": 0.10,
    "Furniture": 0.15,
    "Office Supplies": 0.15,
    "Stationery": 0.08
}

df["Discount_Rate"] = df["Category"].map(disc_rates)

df["Final_Price"] = df["Price"] * (1 - df["Discount_Rate"])

print(df[[
    "Product",
    "Category",
    "Price",
    "Discount_Rate",
    "Final_Price"
]])


# 4. Calculate Revenue

df["Revenue"] = df["Price"] * df["Quantity"]


# 5. Grouping and Aggregation
# Calculate revenue category-wise

category_sales = df.groupby("Category")["Revenue"].sum()

print("\nCategory-wise Revenue:")
print(category_sales.round(2))


# 6. Calculate multiple aggregate values

category_report = df.groupby("Category").agg(
    Total_ord=("OrderID", "count"),
    Total_qty=("Quantity", "sum"),
    Total_rev=("Revenue", "sum"),
    Avg_order_revenue=("Revenue", "mean"),
    Avg_Unit_price=("Price", "mean")
)

print("\nCategory-wise Report:")
print(category_report.round(2))


#Overall Sales Summary
print("Total Revenue:",df["Revenue"].sum())
print("Total Quantity sold",df["Quantity"].sum())
print("Average revenue ")


##Concat and merge - Combining datasets
#concatenating dataframes
group1=pd.DataFrame({
    "Name":["Swara","Bharat"],
    "Marks":[85,78]
})

group2=pd.DataFrame({
    "Name":["Charu","Dev"],
    "Marks":[65,98]

})

combines=pd.concat([group1,group2],ignore_index=True)
print(combines)

#Merging two dataframes
students=pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Ashish","Charu","Dev"]
})

marks=pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[87,84,96],
    "ADBMS":[85,86,86],
    "NT":[74,65,68]
})

result=pd.merge(
    students,marks,on="Rno"
)
print(result)


##Join:inner outer left
#Outer join
r3=pd.merge(students,marks,on="Rno",how="outer")
print(r3)


##Date and Time data
#Create a date column
sensor_data=pd.DataFrame({
    "Date":["2026-12-01 09:00","2026-12-01 10:00","2026-12-01 10:00","2026-12-02 12:00","2026-12-02 01:00"],
    "Tempreture":[25,30,31,29,31],
    "Humidity":[65,60,58,63,61]
})

sensor_data["Date"]=pd.to_datetime(sensor_data["Date"])
print(sensor_data)

# #Extract date components
# sensor_data["Date"]=sensor_data["Date"].dt.day
# sensor_data["Hour"]=sensor_data["Date"].at.hour
# print(sensor_data)

# Extract date components
sensor_data["Day"] = sensor_data["Date"].dt.day
sensor_data["Hour"] = sensor_data["Date"].dt.hour

print(sensor_data)

#Daily Average Temprature
sensor_data["Dateonly"]=sensor_data["Date"].dt.date
daily_avg=sensor_data.groupby(
    "Dateonly"
)["Tempreture"].mean()
print(daily_avg)