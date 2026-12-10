import nflreadpy as nfl

sched = nfl.load_schedules([2025]).to_pandas()
played = sched[sched["home_score"].notna()]

# home_win_rate = (played["home_score"] > played["away_score"]).mean()
# print(f"Home teams won {home_win_rate:.1%} of game in 2025")

biggest_margin_victory = (played["home_score"] - played["away_score"]).abs().idxmax()
print(
    f"The biggest margin of victory was {biggest_margin_victory} between {played.loc[biggest_margin_victory, 'home_team']} and {played.loc[biggest_margin_victory, 'away_team']} in week {played.loc[biggest_margin_victory, 'week']}"
)
