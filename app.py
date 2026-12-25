

import streamlit as st
import pandas as pd
import re
from urllib.parse import quote
from datetime import date

# =========================================
# INSTAGRAM PROFILE EXPLORER
# =========================================

st.set_page_config(
    page_title="Instagram Profile Explorer",
    page_icon="📸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================
# CUSTOM DESIGN
# =========================================

st.markdown("""
<style>
.main-title {
    font-size: 34px;
    font-weight: 800;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: gray;
}
.profile-card {
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #cccccc;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# =========================================
# HEADER
# =========================================

st.markdown(
    '<div class="main-title">📸 Instagram Profile Explorer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Instagram search and profile organizer</div>',
    unsafe_allow_html=True
)

st.divider()

# =========================================
# SIDEBAR
# =========================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select section",
    [
        "Home",
        "Instagram Search",
        "Username Organizer",
        "Follower Range",
        "Export Results",
        "About"
    ]
)

# =========================================
# SESSION DATA
# =========================================

if "profiles" not in st.session_state:
    st.session_state.profiles = []

# =========================================
# HOME
# =========================================

if page == "Home":

    st.subheader("Welcome")

    st.write("""
    This application helps you organize Instagram profile
    searches and save known usernames.

    Features:
    - Instagram search launcher
    - Username organizer
    - Public profile links
    - Follower range categorization
    - CSV export
    """)

    c1, c2, c3 = st.columns(3)

    c1.metric("Saved profiles", len(st.session_state.profiles))
    c2.metric("Maximum display", "20")
    c3.metric("Platform", "Instagram")

    st.info(
        "Instagram controls search suggestions and account visibility."
    )

# =========================================
# INSTAGRAM SEARCH
# =========================================

elif page == "Instagram Search":

    st.header("Instagram Search")

    name = st.text_input(
        "Name or general keyword",
        placeholder="Enter name or keyword"
    )

    place = st.text_input(
        "City or location keyword",
        placeholder="Enter city or place"
    )

    st.caption(
        "DOB-based identification of private individuals is not supported."
    )

    if st.button("Open Instagram Search", use_container_width=True):

        if name.strip():

            st.success("Search details prepared.")

            st.write("Keyword:", name)

            if place.strip():
                st.write("Location:", place)

            st.link_button(
                "Open Instagram",
                "https://www.instagram.com/explore/search/",
                use_container_width=True
            )

            st.caption(
                "Enter your search term in Instagram's search box."
            )

        else:
            st.warning("Please enter a search keyword.")

# =========================================
# USERNAME ORGANIZER
# =========================================

elif page == "Username Organizer":

    st.header("Username Organizer")

    st.write(
        "Add up to 20 usernames that you already know "
        "or have permission to organize."
    )

    username = st.text_input(
        "Instagram username",
        placeholder="Example: username123"
    )

    account_type = st.selectbox(
        "Account type",
        ["Unknown", "Public", "Private"]
    )

    if st.button("Add Username"):

        clean = username.strip().lstrip("@")

        if not re.fullmatch(r"[A-Za-z0-9._]{1,30}", clean):
            st.error("Enter a valid Instagram username.")

        elif any(
            p["username"].lower() == clean.lower()
            for p in st.session_state.profiles
        ):
            st.warning("Username already exists.")

        elif len(st.session_state.profiles) >= 20:
            st.warning("Maximum of 20 saved usernames.")

        else:
            st.session_state.profiles.append({
                "username": clean,
                "account_type": account_type,
                "followers": None
            })

            st.success("Username saved.")

    st.divider()

    for index, profile in enumerate(
        st.session_state.profiles,
        start=1
    ):

        st.markdown(
            f"**{index}. @{profile['username']}**"
        )

        st.write("Account type:", profile["account_type"])

        st.link_button(
            "Open Instagram Profile",
            "https://www.instagram.com/"
            + quote(profile["username"])
            + "/"
        )

# =========================================
# FOLLOWER RANGE
# =========================================

elif page == "Follower Range":

    st.header("Follower Range Organizer")

    follower_count = st.number_input(
        "Enter publicly displayed follower count",
        min_value=0,
        max_value=1000000000,
        value=0,
        step=1
    )

    if st.button("Calculate Range"):

        if follower_count <= 1000:
            result = "1–1,000"

        elif follower_count <= 5000:
            result = "1,001–5,000"

        elif follower_count <= 10000:
            result = "5,001–10,000"

        elif follower_count <= 50000:
            result = "10,001–50,000"

        else:
            result = "Above 50,000"

        st.success("Follower range: " + result)

    st.caption(
        "This categorizes a count you enter manually; "
        "it does not retrieve or predict followers."
    )

# =========================================
# EXPORT RESULTS
# =========================================

elif page == "Export Results":

    st.header("Export Saved Profiles")

    if st.session_state.profiles:

        dataframe = pd.DataFrame(
            st.session_state.profiles
        )

        st.dataframe(
            dataframe,
            use_container_width=True
        )

        csv_data = dataframe.to_csv(index=False)

        st.download_button(
            "Download CSV",
            data=csv_data,
            file_name="instagram_profiles.csv",
            mime="text/csv"
        )

    else:
        st.info("No usernames saved yet.")

# =========================================
# ABOUT
# =========================================

elif page == "About":

    st.header("About this application")

    st.write("""
    Instagram Profile Explorer is a profile-search
    and username organization application.

    Privacy and access limitations:

    1. It does not bypass private account settings.
    2. It does not retrieve private posts.
    3. It does not identify people through DOB matching.
    4. Instagram controls its own search results.
    5. Follower counts must be supplied or verified
       through authorized data sources.
    """)

    st.write("Built using Python and Streamlit.")

# =========================================
# FOOTER
# =========================================

st.divider()

st.caption(
    "Instagram Profile Explorer | Python + Streamlit"
)

