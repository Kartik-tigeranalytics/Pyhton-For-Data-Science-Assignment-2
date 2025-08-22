import pandas as pd

file_path = "E:\Internship\Ass 2\SalesData.xlsx"
df = pd.read_excel(file_path, sheet_name="Sales Data")

region_summary = df.groupby("Region").agg(
    salesmen_count=("SalesMan", "nunique"),
    total_sales=("Sale_amt", "sum")
).reset_index()

print(region_summary)
