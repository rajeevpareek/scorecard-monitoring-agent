import numpy as np
import pandas as pd


def calculate_psi(df: pd.DataFrame) -> float:
    """Return the PSI between development_pct and current_pct."""
    dev = df["development_pct"] / 100
    cur = df["current_pct"] / 100

    psi_per_band = (dev - cur) * np.log(dev / cur)
    print(psi_per_band)
    return float(psi_per_band.sum())


if __name__ == "__main__":
    df = pd.read_csv("scorecard.csv")
    print(calculate_psi(df))