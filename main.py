
from fastapi import FastAPI, HTTPException
import pandas as pd
from pathlib import Path

app = FastAPI(title="Pakistan Cricket API")

BASE_DIR = Path(__file__).resolve().parent

# Updated CSV filename
CSV_FILE = BASE_DIR / "pakistan_men_match_results_with_home_away.csv"


@app.get("/")
def home():
    return {
        "message": "Pakistan Cricket API is running!",
        "dataset": CSV_FILE.name,
        "total_matches": len(pd.read_csv(CSV_FILE))
    }


@app.get("/matches")
def get_matches():
    if not CSV_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Cricket CSV file not found"
        )

    df = pd.read_csv(CSV_FILE)

    # Replace missing values (NaN) with None
    df = df.astype(object).where(pd.notna(df), None)

    return df.to_dict(orient="records")
