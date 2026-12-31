import streamlit as st

from src.analysis import score
from src.charts import daily_volume, timeline
from src.load_data import load

st.set_page_config(page_title="FinGuard AI Pro", layout="wide")
st.title("FinGuard AI Pro")

upload = st.sidebar.file_uploader("Upload transactions CSV", type="csv")
multiple = st.sidebar.slider("Flag amounts above this multiple of the account's median", 2.0, 20.0, 5.0)

try:
    df = score(load(upload or "data/transactions.csv"), multiple)
except FileNotFoundError:
    st.info("No data yet. Run: python make_data.py")
    st.stop()
except ValueError as err:
    st.error(str(err))
    st.stop()

channels = st.sidebar.multiselect("Channels", sorted(df["channel"].unique()))
if channels:
    df = df[df["channel"].isin(channels)]

flagged = df[df["risk"] != "Low"]
a, b, c = st.columns(3)
a.metric("Transactions", f"{len(df):,}")
b.metric("Total value", f"₹{df['amount'].sum():,.0f}")
c.metric("Flagged for review", len(flagged))

st.plotly_chart(timeline(df))
st.plotly_chart(daily_volume(df))

st.subheader("Review list")
st.dataframe(flagged.sort_values("amount", ascending=False), hide_index=True)
st.download_button("Download review list", flagged.to_csv(index=False), "flagged.csv")
