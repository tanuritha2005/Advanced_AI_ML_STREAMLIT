import streamlit as st
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

st.title("Movie Recommender")

movies = ["Inception", "Interstellar", "Titanic"]
data = [[1,1,0],[1,1,0],[0,0,1]]

df = pd.DataFrame(data, index=movies)
similarity = cosine_similarity(df)

movie = st.selectbox("Select Movie", movies)

idx = movies.index(movie)
scores = list(enumerate(similarity[idx]))
scores = sorted(scores, key=lambda x: x[1], reverse=True)

st.write("Recommended:")
for i in scores[1:]:
    st.write(movies[i[0]])
