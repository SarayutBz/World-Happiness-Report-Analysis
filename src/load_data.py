import pandas as pd
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data")

COL_MAPS = {
    2015: {
        "Country": "Country",
        "Happiness Score": "Score",
        "Economy (GDP per Capita)": "GDP",
        "Family": "Social",
        "Health (Life Expectancy)": "Health",
        "Freedom": "Freedom",
        "Generosity": "Generosity",
        "Trust (Government Corruption)": "Corruption",
    },
    2016: {
        "Country": "Country",
        "Happiness Score": "Score",
        "Economy (GDP per Capita)": "GDP",
        "Family": "Social",
        "Health (Life Expectancy)": "Health",
        "Freedom": "Freedom",
        "Generosity": "Generosity",
        "Trust (Government Corruption)": "Corruption",
    },
    2017: {
        "Country": "Country",
        "Happiness.Score": "Score",
        "Economy..GDP.per.Capita.": "GDP",
        "Family": "Social",
        "Health..Life.Expectancy.": "Health",
        "Freedom": "Freedom",
        "Generosity": "Generosity",
        "Trust..Government.Corruption.": "Corruption",
    },
    2018: {
        "Country or region": "Country",
        "Score": "Score",
        "GDP per capita": "GDP",
        "Social support": "Social",
        "Healthy life expectancy": "Health",
        "Freedom to make life choices": "Freedom",
        "Generosity": "Generosity",
        "Perceptions of corruption": "Corruption",
    },
    2019: {
        "Country or region": "Country",
        "Score": "Score",
        "GDP per capita": "GDP",
        "Social support": "Social",
        "Healthy life expectancy": "Health",
        "Freedom to make life choices": "Freedom",
        "Generosity": "Generosity",
        "Perceptions of corruption": "Corruption",
    },
}


def load_year(year: int) -> pd.DataFrame:
    file = os.path.join(DATA_PATH, f"{year}.csv")
    df = pd.read_csv(file)
    df = df.rename(columns=COL_MAPS[year])
    keep = [
        "Country",
        "Score",
        "GDP",
        "Social",
        "Health",
        "Freedom",
        "Generosity",
        "Corruption",
    ]
    df = df[[c for c in keep if c in df.columns]]
    df["Year"] = year
    return df


def load_all() -> pd.DataFrame:
    frames = [load_year(y) for y in [2015, 2016, 2017, 2018, 2019]]
    df = pd.concat(frames, ignore_index=True)
    df = df.dropna(subset=["Score"])
    return df


if __name__ == "__main__":
    df = load_all()
    print(f"Loaded {len(df)} rows")
    print(df.head())
