import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Spotify Song Popularity Predictor",
    page_icon="🎧",
    layout="centered"
)

st.title("🎧 Spotify Song Popularity Predictor")
st.write(
    "This deployed analytics tool estimates a song's popularity potential using Spotify-style audio features. "
    "It supports music producers, artists, and platform decision-makers by turning song characteristics into an interpretable popularity score."
)

st.divider()

st.sidebar.header("About This App")
st.sidebar.write(
    "Project: Analyzing and Predicting Song Popularity Using Spotify Audio Features"
)
st.sidebar.write("Framework: Problem → Data → Insights → Deployment")
st.sidebar.write("Approach: Descriptive + Predictive Analytics")

tab1, tab2, tab3 = st.tabs(["Predict Popularity", "Feature Impact", "Decision Support"])

with tab1:
    st.subheader("Enter Song Features")

    danceability = st.slider("Danceability", 0.0, 1.0, 0.65, 0.01)
    energy = st.slider("Energy", 0.0, 1.0, 0.60, 0.01)
    valence = st.slider("Valence / Positivity", 0.0, 1.0, 0.55, 0.01)
    acousticness = st.slider("Acousticness", 0.0, 1.0, 0.30, 0.01)
    loudness = st.slider("Loudness", 0.0, 1.0, 0.65, 0.01)
    tempo = st.slider("Tempo (BPM)", 50, 200, 120)

    # Heuristic scoring model for deployed demonstration
    score = (
        danceability * 22 +
        energy * 22 +
        valence * 16 +
        (1 - acousticness) * 14 +
        loudness * 12 +
        min(tempo / 180, 1) * 14
    )

    prediction = round(max(0, min(score, 100)), 1)

    if st.button("Predict Popularity"):
        st.metric("Predicted Popularity Score", f"{prediction}/100")

        if prediction >= 75:
            st.success("High popularity potential")
            st.write("This song has strong commercial potential based on the selected audio characteristics.")
        elif prediction >= 50:
            st.warning("Moderate popularity potential")
            st.write("This song may perform reasonably well, but improvements to key features could increase its potential.")
        else:
            st.error("Low popularity potential")
            st.write("This song may need adjustments to better align with popular audio patterns.")

        st.write("### Business Interpretation")
        st.write(
            "A non-technical stakeholder can use this score to compare song ideas, identify improvement areas, "
            "and support marketing or production decisions before release."
        )

with tab2:
    st.subheader("Feature Impact")
    st.write("The chart below shows how much each feature contributes to the predicted score.")

    feature_data = pd.DataFrame({
        "Feature": [
            "Danceability",
            "Energy",
            "Valence",
            "Low Acousticness",
            "Loudness",
            "Tempo"
        ],
        "Contribution": [
            danceability * 22,
            energy * 22,
            valence * 16,
            (1 - acousticness) * 14,
            loudness * 12,
            min(tempo / 180, 1) * 14
        ]
    })

    st.bar_chart(feature_data.set_index("Feature"))

    st.write("### Key Insight")
    st.write(
        "Danceability and energy are weighted heavily because popular songs often perform better when they are engaging, energetic, and easy to listen to."
    )

with tab3:
    st.subheader("Decision Support Summary")

    st.write("This tool supports decision-makers by helping answer three project questions:")
    st.write("1. Which audio features are associated with popularity?")
    st.write("2. Can popularity be estimated from song characteristics?")
    st.write("3. How can artists or producers use data to guide creative decisions?")

    st.write("### Recommended Action")
    if energy < 0.5:
        st.write("- Consider increasing energy to improve commercial appeal.")
    if danceability < 0.5:
        st.write("- Consider improving danceability for broader listener engagement.")
    if acousticness > 0.6:
        st.write("- High acousticness may reduce mainstream popularity potential depending on genre.")
    if valence < 0.4:
        st.write("- A more positive tone may improve accessibility for wider audiences.")

    st.write("### Deployment")
    st.write(
        "The solution is deployed through Streamlit, making the analytical model accessible through a simple web interface."
    )
