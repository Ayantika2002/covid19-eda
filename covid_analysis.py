"""
COVID-19 Global Trends — Exploratory Data Analysis
----------------------------------------------------
A beginner-friendly project using Python (Pandas, Matplotlib, Seaborn).

WHAT THIS SCRIPT DOES:
1. Downloads the dataset (only if not already saved locally)
2. Loads and cleans it
3. Filters to a few countries for comparison
4. Analyzes total cases/deaths and trends over time
5. Creates and saves 4 charts as PNG images
6. Prints a short summary of findings

HOW TO RUN:
    python covid_analysis.py
(Run this in the VS Code terminal, inside your project folder)
"""

import os
import urllib.request
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------------------------
# STEP 1: Download the dataset (only if we don't have it yet)
# ----------------------------------------------------
DATA_URL = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv"
DATA_FILE = "owid-covid-data.csv"

if not os.path.exists(DATA_FILE):
    print("Downloading dataset... this may take a minute (it's a large file).")
    urllib.request.urlretrieve(DATA_URL, DATA_FILE)
    print("Download complete.")
else:
    print("Dataset already downloaded, using local copy.")

# ----------------------------------------------------
# STEP 2: Load the dataset into Pandas
# ----------------------------------------------------
df = pd.read_csv(DATA_FILE)
print(f"\nDataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# Convert the date column to an actual date type (not just text)
df["date"] = pd.to_datetime(df["date"])

# ----------------------------------------------------
# STEP 3: Pick a few countries to compare
# ----------------------------------------------------
# Feel free to change these to any countries you're interested in
countries = ["India", "United States", "United Kingdom", "Brazil"]
df_countries = df[df["location"].isin(countries)].copy()

# ----------------------------------------------------
# STEP 4: Clean the data
# ----------------------------------------------------
# Keep only the columns we actually need for this analysis
columns_needed = ["location", "date", "total_cases", "new_cases", "total_deaths", "new_deaths", "population"]
df_countries = df_countries[columns_needed]

# Fill missing new_cases/new_deaths with 0 (no new cases reported that day)
df_countries["new_cases"] = df_countries["new_cases"].fillna(0)
df_countries["new_deaths"] = df_countries["new_deaths"].fillna(0)

# Drop rows where total_cases is still missing (very early dates before tracking started)
df_countries = df_countries.dropna(subset=["total_cases"])

print(f"Cleaned dataset: {df_countries.shape[0]} rows remaining for {len(countries)} countries")

# ----------------------------------------------------
# STEP 5: Analysis — latest totals per country
# ----------------------------------------------------
latest = df_countries.sort_values("date").groupby("location").tail(1)
latest = latest[["location", "total_cases", "total_deaths"]].sort_values("total_cases", ascending=False)

print("\n--- Latest totals by country ---")
print(latest.to_string(index=False))

# ----------------------------------------------------
# STEP 6: Visualizations
# ----------------------------------------------------
sns.set_style("whitegrid")
os.makedirs("charts", exist_ok=True)

# Chart 1: Total cases over time (line chart)
plt.figure(figsize=(10, 6))
for country in countries:
    country_data = df_countries[df_countries["location"] == country]
    plt.plot(country_data["date"], country_data["total_cases"], label=country)
plt.title("Total COVID-19 Cases Over Time")
plt.xlabel("Date")
plt.ylabel("Total Cases")
plt.legend()
plt.tight_layout()
plt.savefig("charts/total_cases_over_time.png")
plt.close()
print("\nSaved: charts/total_cases_over_time.png")

# Chart 2: New daily cases (7-day rolling average, smoothed for readability)
plt.figure(figsize=(10, 6))
for country in countries:
    country_data = df_countries[df_countries["location"] == country].copy()
    country_data["new_cases_smooth"] = country_data["new_cases"].rolling(7).mean()
    plt.plot(country_data["date"], country_data["new_cases_smooth"], label=country)
plt.title("Daily New COVID-19 Cases (7-Day Average)")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.legend()
plt.tight_layout()
plt.savefig("charts/daily_new_cases.png")
plt.close()
print("Saved: charts/daily_new_cases.png")

# Chart 3: Total cases by country (bar chart, latest totals)
plt.figure(figsize=(8, 5))
sns.barplot(data=latest, x="location", y="total_cases", hue="location", legend=False)
plt.title("Total Confirmed Cases by Country (Latest)")
plt.xlabel("Country")
plt.ylabel("Total Cases")
plt.tight_layout()
plt.savefig("charts/total_cases_by_country.png")
plt.close()
print("Saved: charts/total_cases_by_country.png")

# Chart 4: Total deaths by country (bar chart, latest totals)
plt.figure(figsize=(8, 5))
sns.barplot(data=latest, x="location", y="total_deaths", hue="location", legend=False)
plt.title("Total Deaths by Country (Latest)")
plt.xlabel("Country")
plt.ylabel("Total Deaths")
plt.tight_layout()
plt.savefig("charts/total_deaths_by_country.png")
plt.close()
print("Saved: charts/total_deaths_by_country.png")

# ----------------------------------------------------
# STEP 7: Summary
# ----------------------------------------------------
top_country = latest.iloc[0]["location"]
print("\n--- Summary ---")
print(f"Among the compared countries, {top_country} has the highest total confirmed cases.")
print("Charts have been saved in the 'charts' folder — open them to view your results.")
print("\nDone! Check the 'charts' folder in this project for your 4 PNG images.")