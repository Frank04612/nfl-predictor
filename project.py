import nflreadpy as nfl

sched = nfl.load_schedules([2025]).to_pandas()
home_win = (sched["home_score"] > sched["away_score"]).mean()

print(home_win)
