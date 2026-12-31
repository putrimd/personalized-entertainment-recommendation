"""Streamlit MVP entry point."""
import streamlit as st

st.set_page_config(
    page_title="Personalized Entertainment Recommender",
    page_icon="🎬",
    layout="wide",
)
st.title("🎬 Personalized Entertainment Recommender")
st.caption("Discover movies and TV series tailored to your taste.")
st.info(
    "This project is under development. The first milestone is a "
    "popularity-based baseline; personalized models will follow."
)
st.subheader("Planned experience")
st.write(
    "- Choose favorite titles and genres.\n"
    "- Explore recommendations and similar titles.\n"
    "- Filter discoveries by preferences and streaming platform availability."
)
