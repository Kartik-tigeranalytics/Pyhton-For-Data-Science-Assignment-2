import pandas as pd

file_path = "E:\Internship\Ass 2\diamonds.csv"
diamonds = pd.read_csv(file_path)

diamonds['price'] = diamonds['price'].fillna(diamonds['price'].mean())
print(diamonds['price'].isna().sum())
