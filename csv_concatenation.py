import pandas as pd
import glob
import os

# All the files are in this one variable
joinedfiles = os.path.join("/Users/jackson/Desktop/Baseballdata", "baseball-data*.csv")

# The list contains all the file paths
joinedlist = glob.glob(joinedfiles)

# This concatenates all the files into one
combined = pd.concat(map(pd.read_csv, joinedlist), ignore_index=True)

# Then they are turned into one csv file
combined.to_csv("all-baseball-data.csv", sep=",", index=False)
