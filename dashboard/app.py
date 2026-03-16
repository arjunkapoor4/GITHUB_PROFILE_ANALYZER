import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="GitHub Profile Analyzer", layout="wide")

st.title("🚀 GitHub Profile Analyzer")

username = st.text_input("Enter GitHub Username")

if username:

    profile_url = f"https://api.github.com/users/{username}"
    repos_url = f"https://api.github.com/users/{username}/repos"

    profile = requests.get(profile_url).json()
    repos = requests.get(repos_url).json()

    if "message" in profile:
        st.error("User not found")
    else:

        # PROFILE SECTION
        col1, col2 = st.columns([1,3])

        with col1:
            st.image(profile["avatar_url"], width=150)

        with col2:
            st.subheader(profile["name"])
            st.write(profile["bio"])
            st.write(f"📍 {profile['location']}")

        st.divider()

        # METRICS
        col1, col2, col3 = st.columns(3)

        col1.metric("Followers", profile["followers"])
        col2.metric("Following", profile["following"])
        col3.metric("Public Repos", profile["public_repos"])

        # PROCESS REPOS
        repo_data = []

        for repo in repos:
            repo_data.append({
                "name": repo["name"],
                "stars": repo["stargazers_count"],
                "forks": repo["forks_count"],
                "language": repo["language"]
            })

        df = pd.DataFrame(repo_data)

        # TOTAL STARS
        total_stars = df["stars"].sum()
        total_forks = df["forks"].sum()

        col1, col2 = st.columns(2)
        col1.metric("Total Stars ⭐", total_stars)
        col2.metric("Total Forks 🍴", total_forks)

        st.divider()

        # TOP REPOSITORIES
        st.subheader("⭐ Top Starred Repositories")

        top_repos = df.sort_values(by="stars", ascending=False).head(5)

        st.bar_chart(top_repos.set_index("name")["stars"])

        # LANGUAGE DISTRIBUTION
        st.subheader("🧠 Language Distribution")

        language_counts = df["language"].value_counts()

        st.bar_chart(language_counts)

        # STAR VS FORKS
        st.subheader("📈 Stars vs Forks")

        st.subheader("Stars vs Forks")

        st.scatter_chart(df, x="stars", y="forks")

        # MOST POPULAR REPO
        st.subheader("🔥 Most Popular Repository")

        best_repo = df.loc[df["stars"].idxmax()]

        st.write(f"**{best_repo['name']}**")
        st.write(f"⭐ Stars: {best_repo['stars']}")
        st.write(f"🍴 Forks: {best_repo['forks']}")

        # REPOSITORY TABLE
        st.subheader("📋 Repository Explorer")

        st.dataframe(df.sort_values("stars", ascending=False))