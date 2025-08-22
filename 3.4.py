import pandas as pd

file_path = "E:\Internship\Ass 2\diamonds.csv"
diamonds = pd.read_csv(file_path)

diamonds_cleaned = diamonds.dropna(subset=['carat', 'cut'])
diamonds['volume'] = diamonds.apply(lambda row: row['x'] * row['y'] * row['depth'] if row['depth'] > 60 else 8, axis=1)
print(diamonds[['depth', 'x', 'y', 'volume']].head())
