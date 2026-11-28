"""
RECORD CHECK  -  my version
===========================

Name  :Neema Umukundwa
Lane  : Cyber
Date  :

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

import pandas as pd

with open("my_records.csv", "w") as f:
    f.write("label,value,limit\n")
    f.write("Q1,26,50\n")
    f.write("Q2,45,50\n")
    f.write("Q3,10,50\n")
    f.write("Q4,33,50\n")
    f.write("Q5,39,50\n")

df = pd.read_csv("my_records.csv")

df["percent"] = (df["value"] / df["limit"]) * 100
df["status"] = df["percent"].apply(
    lambda p: "OVER LIMIT" if p >= 100 else ("WARNING" if p >= 90 else "OK")
)

print(df)
print( )
print(df[df["status"] != "OK"])
