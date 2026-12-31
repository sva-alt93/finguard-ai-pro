import plotly.express as px

COLORS = {"Low": "#8aa39b", "Medium": "#e0a100", "High": "#c0392b"}


def daily_volume(df):
    daily = df.groupby(df["date"].dt.date)["amount"].sum().reset_index()
    return px.line(daily, x="date", y="amount", title="Daily transaction value")


def timeline(df):
    return px.scatter(df, x="date", y="amount", color="risk", log_y=True,
                      color_discrete_map=COLORS, hover_data=["account", "channel"],
                      title="Transactions by risk level")
