import pandas as pd

file_path = "E:\Internship\Ass 2\diamonds.csv"
diamonds = pd.read_csv(file_path)

diamonds_cleaned = diamonds.dropna(subset=['carat', 'cut'])
print(diamonds.shape, diamonds_cleaned.shape)
