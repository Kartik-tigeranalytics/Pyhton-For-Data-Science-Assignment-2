import pandas as pd

df = pd.read_csv("imdb.csv", on_bad_lines="skip", low_memory=False)
df_filtered = df[(df["duration"] >= 1800) & (df["duration"] <= 10800)]

print(df_filtered[["title", "duration"]].head(20))
