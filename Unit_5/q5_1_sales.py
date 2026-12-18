# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 5
# Question: 5.1

from pathlib import Path
import pandas as pd

folder = Path(__file__).resolve().parent
products = [("Stationery", "Pen", 15), ("Books", "Atlas", 350),
            ("Books", "Dictionary", 240), ("Stationery", "Folder", 55)]
rows = []
for i, date in enumerate(pd.date_range("2026-01-01", periods=18)):
    category, product, price = products[i % 4]
    region = ["North", "South", "East"][i % 3]
    rows.append([1001 + i, date, region, category, product, 1 + i % 7, price])

sales = pd.DataFrame(rows, columns=["Order_ID", "Date", "Region", "Category",
                                   "Product", "Units_Sold", "Unit_Price"])
sales.loc[2, "Region"] = None
sales.loc[5, "Units_Sold"] = None
sales.loc[8, "Unit_Price"] = None
sales = pd.concat([sales, sales.iloc[[1, 4]]], ignore_index=True)
sales.to_csv(folder / "raw_sales.csv", index=False)

clean = sales.drop_duplicates().copy()
clean["Region"] = clean["Region"].fillna(clean["Region"].mode().iloc[0])
clean["Units_Sold"] = clean["Units_Sold"].fillna(clean["Units_Sold"].median())
prices = clean.groupby("Product")["Unit_Price"].transform("median")
clean["Unit_Price"] = clean["Unit_Price"].fillna(prices)
# Pandas matches the two Series by row index.
clean["Total_Sales"] = clean["Units_Sold"].mul(clean["Unit_Price"])
clean.to_csv(folder / "clean_sales.csv", index=False)
print("First five orders over Rs 500:")
print(clean.loc[clean["Total_Sales"] > 500, ["Order_ID", "Total_Sales"]].iloc[:5])
print(clean.describe())
summary = clean.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
print(summary)
summary.to_csv(folder / "sales_summary.csv", float_format="%.2f")
