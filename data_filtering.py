from pybaseball import batting_stats
import os
import pandas as pd

# This list contains all the excluded elements from the data
exclude = ["Name", "Team", "G", "HBP", "SLG",  "RBI",  "OPS", "IDfg", "Age", "R", "IBB", "GDP", "SB", "CS", "GB", "FB","LD","IFFB","Pitches","IFH","BU","BUH","BB%","K%","BB/K","ISO","BABIP","GB/FB","LD%","GB%","FB%","IFFB%","HR/FB", "IFH%", "BUH%", "wOBA", "wRAA", "wRC", "Bat", "Fld", "Rep", "Pos", "RAR", "WAR", "Dol", "Spd", "wRC+", "WPA", "-WPA", "+WPA", "RE24", "REW", "pLI", "phLI", "PH", "WPA/LI", "Clutch", "FB% (Pitch)", "FBv", "SL%", "SLv", "CT%", "CTv", "CB%", "CBv", "CH%", "CHv", "SF%", "SFv", "KN%", "KNv", "XX%", "PO%", "wFB", "wSL", "wCT", "wCB", "wCH", "wSF", "wKN", "wFB/C", "wSL/C", "wCT/C", "wCB/C", "wCH/C", "wSF/C", "wKN/C", "O-Swing%", "Z-Swing%", "Swing%", "O-Contact%", "Z-Contact%", "Contact%", "Zone%", "F-Strike%", "SwStr%", "BsR", "FA% (sc)", "FT% (sc)", "FC% (sc)", "FS% (sc)", "FO% (sc)", "SI% (sc)", "SL% (sc)", "CU% (sc)", "KC% (sc)", "EP% (sc)", "CH% (sc)", "SC% (sc)", "KN% (sc)", "UN% (sc)", "vFA (sc)", "vFT (sc)", "vFC (sc)", "vFS (sc)", "vFO (sc)", "vSI (sc)", "vSL (sc)", "vCU (sc)", "vKC (sc)", "vEP (sc)", "vCH (sc)", "vSC (sc)", "vKN (sc)", "FA-X (sc)", "FT-X (sc)", "FC-X (sc)", "FS-X (sc)", "FO-X (sc)", "SI-X (sc)", "SL-X (sc)", "CU-X (sc)", "KC-X (sc)", "EP-X (sc)", "CH-X (sc)", "SC-X (sc)", "KN-X (sc)", "FA-Z (sc)", "FT-Z (sc)", "FC-Z (sc)", "FS-Z (sc)", "FO-Z (sc)", "SI-Z (sc)", "SL-Z (sc)", "CU-Z (sc)", "KC-Z (sc)", "EP-Z (sc)", "CH-Z (sc)", "SC-Z (sc)", "KN-Z (sc)", "wFA (sc)", "wFT (sc)", "wFC (sc)", "wFS (sc)", "wFO (sc)", "wSI (sc)", "wSL (sc)", "wCU (sc)", "wKC (sc)", "wEP (sc)", "wCH (sc)", "wSC (sc)", "wKN (sc)", "wFA/C (sc)", "wFT/C (sc)", "wFC/C (sc)", "wFS/C (sc)", "wFO/C (sc)", "wSI/C (sc)", "wSL/C (sc)", "wCU/C (sc)", "wKC/C (sc)", "wEP/C (sc)", "wCH/C (sc)", "wSC/C (sc)", "wKN/C (sc)", "O-Swing% (sc)", "Z-Swing% (sc)", "Swing% (sc)", "O-Contact% (sc)", "Z-Contact% (sc)", "Contact% (sc)", "Zone% (sc)", "Pace", "Def", "wSB", "UBR", "Age Rng", "Off", "Lg", "wGDP", "Pull%", "Cent%", "Oppo%", "Soft%", "Med%", "Hard%", "TTO%", "CH% (pi)", "CS% (pi)", "CU% (pi)", "FA% (pi)", "FC% (pi)", "FS% (pi)", "KN% (pi)", "SB% (pi)", "SI% (pi)", "SL% (pi)", "XX% (pi)", "vCH (pi)", "vCS (pi)", "vCU (pi)", "vFA (pi)", "vFC (pi)", "vFS (pi)", "vKN (pi)", "vSB (pi)", "vSI (pi)", "vSL (pi)", "vXX (pi)", "CH-X (pi)", "CS-X (pi)", "CU-X (pi)", "FA-X (pi)", "FC-X (pi)", "FS-X (pi)", "KN-X (pi)", "SB-X (pi)", "SI-X (pi)", "SL-X (pi)", "XX-X (pi)", "CH-Z (pi)", "CS-Z (pi)", "CU-Z (pi)", "FA-Z (pi)", "FC-Z (pi)", "FS-Z (pi)", "KN-Z (pi)", "SB-Z (pi)", "SI-Z (pi)", "SL-Z (pi)", "XX-Z (pi)", "wCH (pi)", "wCS (pi)", "wCU (pi)", "wFA (pi)", "wFC (pi)", "wFS (pi)", "wKN (pi)", "wSB (pi)", "wSI (pi)", "wSL (pi)", "wXX (pi)", "wCH/C (pi)", "wCS/C (pi)", "wCU/C (pi)", "wFA/C (pi)", "wFC/C (pi)", "wFS/C (pi)", "wKN/C (pi)", "wSB/C (pi)", "wSI/C (pi)", "wSL/C (pi)", "wXX/C (pi)", "O-Swing% (pi)", "Z-Swing% (pi)", "Swing% (pi)", "O-Contact% (pi)", "Z-Contact% (pi)", "Contact% (pi)", "Zone% (pi)", "Pace (pi)", "FRM", "AVG+", "BB%+", "K%+", "OBP+", "SLG+", "ISO+", "BABIP+", "LD+%", "GB%+", "FB%+", "HR/FB%+", "Pull%+", "Cent%+", "Oppo%+", "Soft%+", "Med%+", "Hard%+", "EV", "LA", "Barrels", "Barrel%", "maxEV", "HardHit", "HardHit%", "Events", "CStr%", "CSW%", "xBA", "xSLG", "xwOBA", "L-WAR"]
years = [2018, 2019, 2020, 2021, 2022, 2023, 2024]
# , "AB" "H","OBP",
print(1)
for j in years:
    # The data is collected
    data = batting_stats(j, qual=0)
    filtereddata = data[data["AVG"]>0]
    # And the useless data is removed
    filtereddata = filtereddata.drop(columns= exclude)

    # Then it is turned into a csv file
    filtereddata.to_csv(f"baseball-data-{j}.csv", sep=",", index=False)


print(2)
# Path to the folder containing the CSV files
folder_path = '/Users/jackson/Desktop/Pycharm/Math-IA-Baseball-Data/'

# List all CSV files in the folder
csv_files = [file for file in os.listdir(folder_path) if file.endswith('.csv')]
print(3)
# Combine all CSV files into one DataFrame
combined_df = pd.concat([pd.read_csv(os.path.join(folder_path, file)) for file in csv_files], ignore_index=True)

# Display the combined DataFrame
print(combined_df.head())

# Save the combined DataFrame to a new CSV file (optional)
combined_df.to_csv('combined_baseball_data.csv', index=False)
print(4)