import pandas as pd

file_path = "E:\Internship\Ass 2\SalesData.xlsx"
df = pd.read_excel(file_path, sheet_name="Sales Data")

df["Year"] = df["OrderDate"].dt.year
total_sales_year_region = df.groupby(["Year", "Region"])["Sale_amt"].sum().reset_index()
print(total_sales_year_region)
