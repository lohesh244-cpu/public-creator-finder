
import streamlit as st
from urllib.parse import quote_plus
import requests
from bs4 import BeautifulSoup
import re

st.set_page_config(
    page_title="Instagram Profile Finder",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Instagram Profile Finder")
st.write("Find publicly indexed Instagram profile suggestions.")

name = st.text_input("Name or general keyword")
place = st.text_input("City or place")

follower_range = st.selectbox(
    "Follower range",
    [
        "Any",
        "1–1,000",
        "1,001–5,000",
        "5,001–10,000",
        "10,001+"
    ]
)

st.caption(
    "DOB matching and identification of private individuals "
    "are not supported. Follower ranges require verified data."
)

if st.button("Find Profile Suggestions"):
    if not name.strip() or not place.strip():
        st.warning("Enter a keyword and place.")
    else:
        query = quote_plus(
            f'site:instagram.com "{name}" "{place}"'
        )

        search_url = (
            "https://www.google.com/search?q=" + query
        )

        st.info(
            "Open the public search results to explore "
            "available Instagram profiles."
        )

        st.link_button(
            "Open Instagram search results",
            search_url
        )

st.divider()
st.subheader("Search limitations")
st.write(
    "This version does not automatically retrieve 20 accounts, "
    "verify identities, access private profile data, "
    "or estimate unknown follower counts."
)

