"""Creates made-up transactions in data/transactions.csv."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000
df = pd.DataFrame({
    "txn_id": [f"T{i:05d}" for i in range(n)],
    "date": pd.Timestamp("2026-10-01") + pd.to_timedelta(rng.integers(0, 92 * 1440, n), unit="min"),
    "account": rng.choice([f"ACC{i:03d}" for i in range(1, 51)], n),
    "channel": rng.choice(["UPI", "Card", "NetBanking", "ATM"], n, p=[0.5, 0.25, 0.15, 0.1]),
    "amount": rng.lognormal(7.5, 1.0, n).round(2),
})
big = rng.choice(n, 25, replace=False)
df.loc[big, "amount"] = (df.loc[big, "amount"] * 20).round(2)
df.sort_values("date").to_csv("data/transactions.csv", index=False)
print("Saved data/transactions.csv")
