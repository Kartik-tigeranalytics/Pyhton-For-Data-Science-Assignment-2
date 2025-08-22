import pandas as pd

file_path = "E:\Internship\Ass 2\diamonds.csv"
diamonds = pd.read_csv(file_path)

duplicate_count = diamonds.duplicated().sum()
print(duplicate_count)
