"""
Reproducible cleaning script for the Netflix Movies and TV Shows dataset.
Run: python clean_netflix.py
Requires: pandas, openpyxl
"""
import pandas as pd
import numpy as np
import re

INPUT_FILE = "netflix_titles.csv"
OUTPUT_FILE = "Netflix_Cleaned.csv"

df = pd.read_csv(INPUT_FILE)
df.columns = [re.sub(r"[^a-z0-9]+", "_", c.strip().lower()).strip("_") for c in df.columns]

for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].map(lambda x: x.strip() if isinstance(x, str) else x)
    df[col] = df[col].replace("", np.nan)

df["type"] = df["type"].str.title()
parsed_dates = pd.to_datetime(df["date_added"], format="%B %d, %Y", errors="coerce")
df["date_added"] = parsed_dates.dt.strftime("%d-%m-%Y")

for col in ["director", "cast", "country", "rating", "duration"]:
    df[col] = df[col].fillna("Not Available")

df = df.drop_duplicates()
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce").astype("Int64")
df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
print("Cleaning complete:", df.shape)
