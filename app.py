import streamlit as st
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- Page config ----------------
st.set_page_config(
    page_title="🎵 Music Recommendation System",
    layout="centered"
)

# ---------------- App Title ----------------
st.title("🎵 Music Recommendation System")
st.write("Select a song to get top 5 similar songs!")
st.info("💡 Tip: To use Dark Mode, click top-right → Settings → Theme → Dark.")

# ---------------- Load Dataset ----------------
data = pd.read_excel("spotify.csv.xlsx", engine="openpyxl")  # or pd.read_csv("spotify.csv")
data = data[["title", "artist", "top genre", "year released", "bpm", "nrgy", "dnce", "val"]]
data = data.rename(columns={"nrgy": "energy", "dnce": "danceability", "val": "valence"})

# ---------------- Backend: Recommendation Function ----------------
def recommend(song_name, df, top_n=5):
    song_name_lower = song_name.lower().strip()
    titles_lower = df['title'].str.lower().str.strip()

    if song_name_lower not in titles_lower.values:
        return []

    index = titles_lower[titles_lower == song_name_lower].index[0]

    # Compute cosine similarity
    features = df[["bpm", "energy", "danceability", "valence"]]
    similarity = cosine_similarity(features)

    scores = list(enumerate(similarity[index]))
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommended_titles = [df.iloc[i[0]]['title'] for i in sorted_scores[1:top_n+1]]
    return recommended_titles

# ---------------- Frontend: Song Selection ----------------
song_list = data["title"].dropna().unique().tolist()
song_input = st.selectbox("Select a song:", song_list)

# ---------------- Display Recommendations ----------------
if song_input:
    st.subheader(f"🎧 Top 5 songs similar to '{song_input}':")

    recommendations = recommend(song_input, data)

    if not recommendations:
        st.write("ℹ No recommendations found.")
    else:
        for rec in recommendations:
            row = data[data['title'].str.lower().str.strip() == rec.lower().strip()].iloc[0]
            st.markdown(f"### 🎵 {rec}")
            st.write(f"Artist: {row['artist']}")
            st.write(f"Genre: {row['top genre']}")
            st.write(f"Year Released: {row['year released']}")
            st.write("---")

    