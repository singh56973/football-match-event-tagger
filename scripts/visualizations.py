import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("D:\\football-match-event-tagger\\data\\raw_match_events.csv")

# EVENT DISTRIBUTION
event_counts = df["event_type"].value_counts()

plt.figure(figsize=(8,5))
event_counts.plot(kind="bar")

plt.title("Event Distribution")
plt.xlabel("Event Type")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("D:\\football-match-event-tagger\\visuals\\event_distribution.png")

print("Saved: event_distribution.png")

# FOULS BY TEAM
fouls = df[df["event_type"] == "Foul"]

team_fouls = fouls["team"].value_counts()

plt.figure(figsize=(8,5))
team_fouls.plot(kind="bar")

plt.title("Fouls By Team")
plt.xlabel("Team")
plt.ylabel("Foul Count")

plt.tight_layout()

plt.savefig("D:\\football-match-event-tagger\\visuals\\fouls_by_team.png")

print("Saved: fouls_by_team.png")