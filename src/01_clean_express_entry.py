
from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)

def load_sample():
    sample_file = RAW / "sample_express_entry_rounds.csv"
    if not sample_file.exists():
        raise FileNotFoundError(f"Expected sample file at {sample_file}")
    df = pd.read_csv(sample_file, parse_dates=["date"])
    return df

def clean_rounds(df: pd.DataFrame) -> pd.DataFrame:
    cols = ["date", "round_type", "invitations_issued", "crs_min"]
    for c in cols:
        if c not in df.columns:
            raise ValueError(f"Missing required column: {c}")
    df = df.sort_values("date").reset_index(drop=True)
    df["invitations_issued"] = pd.to_numeric(df["invitations_issued"], errors="coerce")
    df["crs_min"] = pd.to_numeric(df["crs_min"], errors="coerce")
    return df

def save(df: pd.DataFrame):
    out = OUT / "express_entry_rounds.csv"
    df.to_csv(out, index=False)
    print("Wrote", out)

def main():
    df = load_sample()
    df = clean_rounds(df)
    save(df)

if __name__ == "__main__":
    main()
