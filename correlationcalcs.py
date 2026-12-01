# %%
import pandas
from pathlib import Path

total_travel_numbers_url = "https://raw.githubusercontent.com/noahs7296-ops/nbatravelload/refs/heads/main/total_travel_numbers.csv"
total_travel_numbers = pandas.read_csv(total_travel_numbers_url)

tm_7day_travel_corr_list = []
tm_14day_travel_corr_list = []
tm_30day_travel_corr_list = []
tm_7day_tztravel_corr_list = []
tm_14day_tztravel_corr_list = []
tm_30day_tztravel_corr_list = []

for team in total_travel_numbers['team']:
    team_url = f"https://raw.githubusercontent.com/noahs7296-ops/nbatravelload/refs/heads/main/2526gamelogs/{team}_games_2526_merged.csv"
    team_games = pandas.read_csv(team_url)

    tm_7day_travel_corr = team_games['spread_diff'].corr(team_games['trailing_7daymiles'])
    tm_14day_travel_corr = team_games['spread_diff'].corr(team_games['trailing_14daymiles'])
    tm_30day_travel_corr = team_games['spread_diff'].corr(team_games['trailing_30daymiles'])
    tm_7day_tztravel_corr = team_games['spread_diff'].corr(team_games['trailing_7daytz'])
    tm_14day_tztravel_corr = team_games['spread_diff'].corr(team_games['trailing_14daytz'])
    tm_30day_tztravel_corr = team_games['spread_diff'].corr(team_games['trailing_30daytz'])

    tm_7day_travel_corr_list.append(tm_7day_travel_corr)
    tm_14day_travel_corr_list.append(tm_14day_travel_corr)
    tm_30day_travel_corr_list.append(tm_30day_travel_corr)
    tm_7day_tztravel_corr_list.append(tm_7day_tztravel_corr)
    tm_14day_tztravel_corr_list.append(tm_14day_tztravel_corr)
    tm_30day_tztravel_corr_list.append(tm_30day_tztravel_corr)
    print("Correlations for team:", team)

total_travel_numbers['tm_7day_travel_corr'] = tm_7day_travel_corr_list
total_travel_numbers['tm_14day_travel_corr'] = tm_14day_travel_corr_list
total_travel_numbers['tm_30day_travel_corr'] = tm_30day_travel_corr_list
total_travel_numbers['tm_7day_tztravel_corr'] = tm_7day_tztravel_corr_list
total_travel_numbers['tm_14day_tztravel_corr'] = tm_14day_tztravel_corr_list
total_travel_numbers['tm_30day_tztravel_corr'] = tm_30day_tztravel_corr_list

output_dir = Path("")
output_dir.mkdir(exist_ok=True)
total_travel_numbers.to_csv(output_dir / f"total_travel_numbers.csv", index=False)



# %%



