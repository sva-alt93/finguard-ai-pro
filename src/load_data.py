import pandas as pd

REQUIRED = ["txn_id", "date", "account", "channel", "amount"]


def load(source):
    df = pd.read_csv(source)
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"CSV is missing columns: {', '.join(missing)}")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    return df.dropna(subset=REQUIRED).drop_duplicates("txn_id")
