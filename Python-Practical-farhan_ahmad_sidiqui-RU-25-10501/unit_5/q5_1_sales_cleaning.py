# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", None)


def build_raw():
    data = {
        "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015],
        "Date": pd.to_datetime(["2026-01-05", "2026-01-07", "2026-01-09", "2026-01-12", "2026-01-15",
                                "2026-01-18", "2026-01-21", "2026-01-24", "2026-01-27", "2026-01-30",
                                "2026-02-02", "2026-02-05", "2026-02-08", "2026-02-11", "2026-02-14"]),
        "Region": ["North", "South", "East", "West", "North", "South", np.nan, "West", "North", "East",
                   "South", "West", "East", "North", "South"],
        "Category": ["Electronics", "Furniture", "Electronics", "Clothing", "Clothing", "Electronics", "Furniture",
                     np.nan, "Electronics", "Clothing", "Furniture", "Electronics", "Clothing", "Furniture", "Electronics"],
        "Product": ["Laptop", "Chair", "Phone", "Jacket", "Shirt", "Tablet", "Desk", "Jeans", "Laptop", "Shirt",
                    "Sofa", "Phone", "Jacket", "Desk", "Tablet"],
        "Units_Sold": [3, 5, 8, np.nan, 12, 4, 2, 6, 5, 10, 1, np.nan, 7, 3, 9],
        "Unit_Price": [55000, 3200, 18000, 2500, 900, np.nan, 12000, 1800, 54000, 850, 28000, 17500, 2600, np.nan, 22000],
    }
    df = pd.DataFrame(data)
    # add 2 intentional duplicate rows
    return pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)


def main():
    df = build_raw()
    print("RAW DATA (with NaN and duplicates):")
    print(df, "\n")
    print("Missing values:\n", df.isna().sum(), "\n")

    df = df.drop_duplicates().reset_index(drop=True)
    print(f"After removing duplicates: {len(df)} rows\n")

    for col in ("Units_Sold", "Unit_Price"):
        df[col] = df[col].fillna(df[col].median())
    for col in ("Region", "Category"):
        df[col] = df[col].fillna(df[col].mode()[0])

    # Series arithmetic with index alignment
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
    bonus = pd.Series([500, 750, 1000], index=[0, 1, 2])
    print("Alignment demo (Total_Sales + bonus; unmatched index -> NaN):")
    print((df["Total_Sales"] + bonus).head(5), "\n")

    print("loc  - Electronics orders with Total_Sales > 100000:")
    print(df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] > 100000), ["Order_ID", "Product", "Total_Sales"]], "\n")
    print("iloc - first 3 rows, first 5 columns:")
    print(df.iloc[:3, :5], "\n")

    print("Sales by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
    print("Sales by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
    print("describe():")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

    df.to_csv("cleaned_sales.csv", index=False)


if __name__ == "__main__":
    main()
