from pathlib import Path

import numpy as np
import pandas as pd

RSSI_COLS = [f"rssi_antenna{a}" for a in range(1, 5)]
MISSING_RSSI = -100


def load_observations(path: str | Path) -> pd.DataFrame:
    """Load the RFID CSV and mark 'not read' RSSI values as missing."""
    df = pd.read_csv(path)
    df[RSSI_COLS] = df[RSSI_COLS].replace(MISSING_RSSI, np.nan)
    return df