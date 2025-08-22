import pandas as pd

file_path = "E:\Internship\Ass 2\SalesData.xlsx"
df = pd.read_excel(file_path, sheet_name="Sales Data")

manager_sales = df.groupby("Manager")["Sale_amt"].sum().reset_index()
total_sales = manager_sales["Sale_amt"].sum()

manager_sales["percent_sales"] = (manager_sales["Sale_amt"] / total_sales) * 100
manager_sales = manager_sales[["Manager", "percent_sales"]]

print(manager_sales)
