import pandas as pd

file_path = "E:\Internship\Ass 2\SalesData.xlsx"
df = pd.read_excel(file_path, sheet_name="Sales Data")

reference_date = pd.to_datetime("2020-01-01")
df["days_diff"] = (reference_date - df["OrderDate"]).dt.days

print(df[["OrderDate", "days_diff"]].head())
