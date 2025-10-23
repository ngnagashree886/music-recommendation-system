import pandas as pd

data = pd.read_excel("spotify.csv.xlsx", engine= "openpyxl")
print(data.head())
print(data.columns.tolist())

data = data.dropna()
data = data.drop_duplicates()

data = data[["title", "artist", "top genre", "bpm", "nrgy", "dnce", "val"]]

features = data[["bpm", "nrgy", "dnce", "val"]]

from sklearn.metrics.pairwise import cosine_similarity

similarity = cosine_similarity(features)

def recommend(song_name):
    song_name = song_name.lower()
    if song_name not in data['title'].str.lower().values:
        print("Song not found.")
        return
    index = data[data['title'].str.lower() == song_name].index[0]
    scores = list(enumerate(similarity[index]))
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)
    print(f"\nTop 5 similar songs to '{song_name.title()}':\n")
    for i in sorted_scores[1:6]:
        print(f"{data.iloc[i[0]]['title']} by {data.iloc[i[0]]['artist']}")

recommend("Shape of you")

import seaborn as sns
import matplotlib.pyplot as plt

sns.countplot(x='top genre', data=data.head(50))
plt.xticks(rotation=90)
plt.show()

song_name = input("Enter a song name:")
song_name_lower = song_name.lower()
print(recommend(song_name))