import pandas as pd

file_path = "E:\Internship\Ass 2\SalesData.xlsx"
sales_data = pd.ExcelFile(file_path)
df = sales_data.parse("Sales Data")

least_sales_per_item = df.groupby("Item")["Sale_amt"].min().reset_index()
print(least_sales_per_item)
