import pandas as pd

df = pd.read_csv("E:\Internship\Ass 2\imdb.csv", on_bad_lines="skip", low_memory=False)
df_duration = df.dropna(subset=["duration"])

shortest = df_duration.loc[df_duration["duration"].idxmin(), ["title", "duration"]]
longest = df_duration.loc[df_duration["duration"].idxmax(), ["title", "duration"]]

print("Shortest Runtime Movie:")
print(f"{shortest['title']} - {shortest['duration']} seconds")

print("\nLongest Runtime Movie:")
print(f"{longest['title']} - {longest['duration']} seconds")
