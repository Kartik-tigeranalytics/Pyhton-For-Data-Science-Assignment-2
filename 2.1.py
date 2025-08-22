import pandas as pd

file_path = "E:\\Internship\\Ass 2\\imdb.csv"
imdb_df = pd.read_csv(file_path, on_bad_lines="skip")

fifth_movie_title = imdb_df.loc[4, "title"]
fifth_movie_rating = imdb_df.loc[4, "imdbRating"]
print(fifth_movie_title, fifth_movie_rating)
