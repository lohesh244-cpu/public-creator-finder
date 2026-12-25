


          
    
import streamlit as st
import requests
import pandas as pd
from urllib.parse import quote
import re

# ==========================================
# INSTAGRAM PROFILE SEARCH APPLICATION
# ==========================================

st.set_page_config(
    page_title="Instagram Profile Finder",
    page_icon="📸",
    layout="wide"
)

st.title("📸 Instagram Profile Finder")
st.write("Public profile search and organizer")

# ==========================================
# SESSION STATE
# ==========================================

if "results" not in st.session_state:
    st.session_state.results = []

# ==========================================
# 1. INSTAGRAM CONNECTION
# ==========================================

st.header("1. Instagram Account Connection")

st.write(
    "Use Instagram's own login page. "
    "Do not enter your Instagram password into this app."
)

st.link_button(
    "Open Instagram Login",
    "https://www.instagram.com/accounts/login/"
)

st.info(
    "This button opens Instagram. It does not connect "
    "an API session to this Streamlit application."
)

# ==========================================
# 2. SEARCH DETAILS
# ==========================================

st.divider()
st.header("2. Enter Search Details")

name = st.text_input(
    "Name or general keyword",
    placeholder="Enter name or keyword"
)

place = st.text_input(
    "Place",
    placeholder="Enter city or state"
)

follower_range = st.selectbox(
    "Follower range",
    [
        "Any",
        "1–1,000",
        "1,001–5,000",
        "5,001–10,000",
        "10,001–50,000",
        "Above 50,000"
    ]
)

st.caption(
    "DOB-based identification of private individuals "
    "is not supported."
)

# ==========================================
# 3. PUBLIC SEARCH
# ==========================================

st.divider()
st.header("3. Search Public Profiles")

if st.button("Search Instagram", use_container_width=True):

    if not name.strip():

        st.warning("Enter a search keyword.")

    else:

        search_url = (
            "https://www.instagram.com/explore/search/"
        )

        st.success("Instagram search is ready.")

        st.link_button(
            "Open Instagram Search",
            search_url,
            use_container_width=True
        )

        st.write("Search keyword:", name)

        if place.strip():
            st.write("Place:", place)

        st.write("Follower range:", follower_range)

        st.info(
            "Enter your keyword in Instagram's search box. "
            "Instagram controls the results shown."
        )

# ==========================================
# 4. PROFILE SUGGESTIONS
# ==========================================

st.divider()
st.header("4. Top 20 Profile Suggestions")

st.write(
    "Add usernames from eligible public search results "
    "to organize and compare them."
)

profile_input = st.text_area(
    "Instagram usernames (one per line)",
    placeholder="username1\nusername2\nusername3"
)

if st.button("Prepare Top 20 Results"):

    usernames = [
        x.strip().lstrip("@")
        for x in profile_input.splitlines()
        if x.strip()
    ]

    valid = []

    for username in usernames:

        if re.fullmatch(
            r"[A-Za-z0-9._]{1,30}",
            username
        ):

            if username.lower() not in [
                u.lower() for u in valid
            ]:

                valid.append(username)

    valid = valid[:20]

    st.session_state.results = valid

    if valid:
        st.success(
            f"{len(valid)} usernames organized."
        )
    else:
        st.warning("No valid usernames found.")

# ==========================================
# 5. DISPLAY RESULTS
# ==========================================

if st.session_state.results:

    st.subheader("Matching profile links")

    data = []

    for index, username in enumerate(
        st.session_state.results,
        start=1
    ):

        link = (
            "https://www.instagram.com/"
            + quote(username)
            + "/"
        )

        data.append({
            "Rank": index,
            "Username": "@" + username,
            "Profile URL": link
        })

    df = pd.DataFrame(data)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download results",
        df.to_csv(index=False),
        file_name="instagram_results.csv",
        mime="text/csv"
    )

# ==========================================
# 6. PRIVACY INFORMATION
# ==========================================

st.divider()

st.header("Privacy and technical limitations")

st.write("""
1. Instagram login is handled by Instagram itself.
2. This app does not collect your password.
3. Instagram does not offer unrestricted search
   across all ordinary accounts.
4. Private profile content cannot be accessed.
5. Follower counts are not automatically retrieved.
6. Results are suggestions, not identity verification.
""")

st.caption(
    "Instagram Profile Finder | Python + Streamlit"
)

