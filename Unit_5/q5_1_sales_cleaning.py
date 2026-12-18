# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))

data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                   1011, 1012, 1013, 1014, 1015],
    "Date":       pd.date_range("2026-11-01", periods=15, freq="2D"),
    "Region":     ["North", "South", "East", "West", "North", "South", "East", "West",
                   "North", np.nan, "East", "West", "North", "South", "East"],
    "Category":   ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing",
                   "Grocery", "Electronics", "Clothing", "Grocery", "Electronics",
                   np.nan, "Grocery", "Electronics", "Clothing", "Grocery"],
    "Product":    ["Laptop", "Jacket", "Rice", "Phone", "Shirt", "Oil", "Tablet",
                   "Jeans", "Wheat", "Laptop", "Shoes", "Sugar", "Phone", "Jacket", "Rice"],
    "Units_Sold": [5, 12, 50, 8, np.nan, 40, 6, 15, 60, 4, 10, np.nan, 9, 14, 45],
    "Unit_Price": [55000, 2500, 60, 30000, 900, np.nan, 20000, 1800, 45, 55000,
                   np.nan, 50, 30000, 2500, 60],
}
df = pd.DataFrame(data)
# add 2 intentional duplicate rows
df = pd.concat([df, df.iloc[[2]], df.iloc[[7]]], ignore_index=True)

print("RAW DATA (", df.shape, "):")
print(df, "\n")
print("Missing values per column:\n", df.isna().sum(), "\n")
print("Duplicate rows:", df.duplicated().sum())

# ---- cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\nAfter removing duplicates & imputing:", df.shape)
print("Remaining NaN:", int(df.isna().sum().sum()))

# ---- Series arithmetic & data alignment ----
df = df.set_index("Order_ID")
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

bonus = pd.Series({1001: 1000, 1003: 500, 1020: 300})     # partial index
aligned = df["Total_Sales"] + bonus                      # aligns on index labels
print("\nData alignment demo (NaN where labels do not match):")
print(aligned.head(5))

# ---- loc / iloc ----
print("\nloc  - North region, selected columns:")
print(df.loc[df["Region"] == "North", ["Product", "Units_Sold", "Total_Sales"]])
print("\niloc - first 3 rows, first 4 columns:")
print(df.iloc[:3, :4])

# ---- groupby + agg ----
print("\nSales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\ndescribe():")
print(df.describe())

df.to_csv(os.path.join(BASE, "sales_cleaned.csv"))
print("\nSaved: sales_cleaned.csv")
