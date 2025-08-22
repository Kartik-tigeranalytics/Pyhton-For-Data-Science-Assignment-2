import pandas as pd

file_path = "E:\Internship\Ass 2\SalesData.xlsx"
df = pd.read_excel(file_path, sheet_name="Sales Data")

manager_salesmen = df.groupby("Manager")["SalesMan"].unique().reset_index()
manager_salesmen = manager_salesmen.rename(columns={"SalesMan": "list_of_salesmen"})

print(manager_salesmen)
