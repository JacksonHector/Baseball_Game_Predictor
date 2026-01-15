from pybaseball import schedule_and_record

# This list contains all the excluded elements from the data
exclude = ["R", "RA", "Inn", "Save", "Time", "Attendance", "cLI", "Orig. Scheduled"]
# This is a list of all the teams in the league
teams = ["BAL", "BOS", "CHW", "CLE", "DET", "HOU", "KCR", "LAA", "MIN", "NYY", "OAK", "SEA", "TBR", "TEX", "TOR", "ARI", "ATL", "CHC", "CIN", "COL", "LAD", "MIA", "MIL", "NYM", "PHI", "PIT", "SDP", "SFG", "STL", "WSH"]
# The list of all the years that will be included in the data
years = [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
# Then the data is looped through the temas and all the years
for i in teams:
    for j in years:
        # The data is collected
        data = schedule_and_record(j, i)
        # And the useless data is removed
        filtereddata = data.drop(columns= exclude)
        # Then it is turned into a csv file
        filtereddata.to_csv(f"baseball-data-.csv", sep=",", index=False) #{i}-{j}
