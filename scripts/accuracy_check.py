import pandas as pd

# Load datasets
events = pd.read_csv("D:\\football-match-event-tagger\\data\\raw_match_events.csv")
official = pd.read_csv("D:\\football-match-event-tagger\\data\\official_stats.csv")

# Count tagged goals
tagged_goals = (
    events[events["event_type"] == "Goal"]
    .groupby("match_id")
    .size()
    .reset_index(name="tagged_goals")
)

# Count tagged fouls
tagged_fouls = (
    events[events["event_type"] == "Foul"]
    .groupby("match_id")
    .size()
    .reset_index(name="tagged_fouls")
)

# Merge with official stats
comparison = official.merge(tagged_goals, on="match_id")
comparison = comparison.merge(tagged_fouls, on="match_id")

# Calculate accuracy
comparison["goal_accuracy"] = (
    comparison["tagged_goals"] /
    comparison["official_goals"]
) * 100

comparison["foul_accuracy"] = (
    comparison["tagged_fouls"] /
    comparison["official_fouls"]
) * 100

print("===== TAGGING ACCURACY REPORT =====")
print(comparison)