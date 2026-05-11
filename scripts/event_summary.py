import pandas as pd

# Load dataset
df = pd.read_csv("D:\\football-match-event-tagger\\data\\raw_match_events.csv")

print("===== FOOTBALL EVENT ANALYSIS =====")

# Total events per match
events_per_match = df.groupby("match_id").size()

print("\nEvents Per Match:")
print(events_per_match)

# Most common event type
common_event = df["event_type"].value_counts()

print("\nMost Common Event Types:")
print(common_event)

# Team with most fouls
fouls = df[df["event_type"] == "Foul"]

team_fouls = fouls["team"].value_counts()

print("\nFouls By Team:")
print(team_fouls)

# Goals by team
goals = df[df["event_type"] == "Goal"]

goal_counts = goals["team"].value_counts()

print("\nGoals By Team:")
print(goal_counts)