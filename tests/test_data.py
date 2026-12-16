import pandas as pd

from rssi_locate.data import load_observations


def test_minus_100_becomes_missing(tmp_path):
    csv = tmp_path / "mini.csv"
    pd.DataFrame({
        "TagID": [1],
        "rssi_antenna1": [-60],
        "rssi_antenna2": [-100],
        "rssi_antenna3": [-70],
        "rssi_antenna4": [-75],
    }).to_csv(csv, index=False)

    df = load_observations(csv)

    assert df["rssi_antenna2"].isna().all()
    assert df["rssi_antenna1"].iloc[0] == -60