import pandas as pd

df = pd.read_csv("imdb.csv", on_bad_lines="skip", low_memory=False)
df_sorted = df.sort_values(by=["year", "imdbRating"], ascending=[True, False])

print(df_sorted[["title", "year", "imdbRating"]].head(20))
