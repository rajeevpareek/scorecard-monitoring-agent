import numpy as np
import pandas as pd


def calculate_psi(df: pd.DataFrame) -> float:
    """Return the PSI between development_pct and current_pct."""
    dev = df["development_pct"] / 100
    cur = df["current_pct"] / 100

    psi_per_band = (dev - cur) * np.log(dev / cur)
    #print(psi_per_band)
    return float(psi_per_band.sum())

def find_largest_shifts(df: pd.DataFrame, top_n: int = 3) -> list[dict]:
    """Return the top_n score bands that contribute most to PSI."""
   # raise ValueError("scorecard data is missing the current_pct column")
    result = df.copy()
    result["shift_pct"] = result["current_pct"] - result["development_pct"]
    result["psi_contribution"] = (result["development_pct"] / 100 - result["current_pct"] / 100) * np.log(result["development_pct"] / 100 / (result["current_pct"] / 100))
    result = result.sort_values(by="psi_contribution", ascending=False).head(top_n)
    return result.to_dict(orient="records")

if __name__ == "__main__":
    df = pd.read_csv("scorecard.csv")
    print(calculate_psi(df))
    print(find_largest_shifts(df))