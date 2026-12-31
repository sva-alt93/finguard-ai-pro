import numpy as np


def score(df, multiple=5.0):
    """Rule-based risk flags: unusually large for the account, or late night."""
    out = df.copy()
    typical = out.groupby("account")["amount"].transform("median")
    large = out["amount"] > multiple * typical
    night = out["date"].dt.hour < 5
    out["risk"] = np.select([large & night, large], ["High", "Medium"], "Low")
    out["reason"] = np.select(
        [large & night, large, night],
        ["Large amount at night", "Large amount", "Night time"], "")
    return out
