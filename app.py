
import streamlit as st
from urllib.parse import quote_plus

st.set_page_config(
    page_title="Public Creator Finder",
    page_icon="🔎",
    layout="centered"
)

st.title("🔎 Public Creator Finder")

st.write(
    "Search for publicly known creators "
    "using creator topics and locations."
)

keyword = st.text_input(
    "Creator topic",
    placeholder="Example: Kerala gaming creator"
)

location = st.text_input(
    "Location",
    placeholder="Example: Kerala"
)

if st.button("Search Creators"):
    if keyword.strip() and location.strip():

        query = quote_plus(
            f"{keyword} {location} site:instagram.com"
        )

        url = "https://www.google.com/search?q=" + query

        st.success("Your search is ready!")
        st.link_button(
            "Open public search results",
            url
        )

    else:
        st.warning("Please enter both fields.")

st.caption(
    "This searches public creator-related results. "
    "It does not identify private individuals."
)
