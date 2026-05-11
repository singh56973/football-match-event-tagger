import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("D:\\football-match-event-tagger\\data\\raw_match_events.csv")

st.title("Football Match Event Analytics Dashboard")

# Sidebar filter
match = st.sidebar.selectbox(
    "Select Match",
    df["match_id"].unique()
)

filtered_df = df[df["match_id"] == match]

st.subheader(f"Analysis For {match}")

# Show raw data
st.write(filtered_df)

# Event distribution
event_counts = filtered_df["event_type"].value_counts()

fig, ax = plt.subplots()

event_counts.plot(kind="bar", ax=ax)

ax.set_title("Event Distribution")

st.pyplot(fig)

# Team statistics
team_stats = filtered_df["team"].value_counts()

fig2, ax2 = plt.subplots()

team_stats.plot(kind="bar", ax=ax2)

ax2.set_title("Events By Team")

st.pyplot(fig2)