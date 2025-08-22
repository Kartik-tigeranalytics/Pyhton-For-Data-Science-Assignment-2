import pandas as pd

file_path = "E:\Internship\Ass 2\diamonds.csv"
diamonds = pd.read_csv(file_path)

diamonds_cleaned = diamonds.dropna(subset=['carat', 'cut'])
diamonds_numeric = diamonds_cleaned.select_dtypes(include='number')
print(diamonds_numeric.shape)
print(diamonds_numeric.head())
