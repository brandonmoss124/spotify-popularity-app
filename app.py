import streamlit as st
import numpy as np

st.title("Spotify Song Popularity Predictor")

st.write("Enter song features to estimate popularity score")

danceability = st.slider("Danceability", 0.0, 1.0, 0.5)
energy = st.slider("Energy", 0.0, 1.0, 0.5)
valence = st.slider("Valence (positivity)", 0.0, 1.0, 0.5)
acousticness = st.slider("Acousticness", 0.0, 1.0, 0.5)
tempo = st.slider("Tempo", 50, 200, 120)

prediction = (
    (danceability * 25) +
    (energy * 25) +
    (valence * 20) +
    ((1 - acousticness) * 15) +
    ((tempo / 200) * 15)
)

prediction = int(min(max(prediction, 0), 100))

if st.button("Predict Popularity"):
    st.success(f"Predicted Popularity Score: {prediction} / 100")
