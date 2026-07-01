from main import run
import pandas as pd
from plotly.subplots import make_subplots
import plotly.graph_objects as go
import plotly.io as pio
pio.renderers.default = "browser"



df = run()

df["temperature"] = df["temperature"].str.replace("°C", "", regex=False)
df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")

df["recorded_at"] = pd.to_datetime(df["recorded_at"])
df["city_time"] = df["city"] + " - " + df["recorded_at"].dt.strftime("%H:%M")


# Remove wrong rows
df = df.dropna()

# Sort by time
df = df.sort_values(by="recorded_at")


fig = make_subplots(
    rows=3, cols=1,
    specs=[
        [{"type": "xy"}],
        [{"type": "xy"}],
        [{"type": "domain"}]
    ],
    subplot_titles=("Temperature Trend", "Weather Count", "Distribution"),
    vertical_spacing=0.1
)

#line chart 

fig.add_trace(
    go.Scatter(
        x=df["city_time"],
        y=df["temperature"],
        mode="lines+markers",
        name="Temperature"
    ),
    row=1, col=1
)

# Bar Chart

weather_count = df["weather_condition"].value_counts()
city_list = df.groupby("weather_condition")["city"].apply(list)

fig.add_trace(
    go.Bar(
        x=weather_count.index,
        y=weather_count.values, 
        text=["<br>".join(city_list.get(i, [])) for i in weather_count.index],
        textposition="outside",
        hovertemplate="Condition: %{x}<br>Count: %{y}<br>Cities:<br>%{text}",
        name="Weather Count"
    ),
    row=2, col=1
)

# Pie Chart
fig.add_trace(
    go.Pie(
        labels=weather_count.index,
        values=weather_count.values,
        text=["<br>".join(city_list.get(i, [])) for i in weather_count.index],
        textinfo="label+percent", 
        hovertemplate="Condition: %{label}<br>Count: %{value}<br>Cities:<br>%{text}",
        name="Weather Distribution"
    ),
    row=3, col=1
)

fig.update_layout(
    title="Weather Dashboard",
    height=900,
    margin=dict(t=80, b=50),

    # X & Y axis for Line chart
    xaxis_title="Date-Time & City",
    yaxis_title="Temperature (°C)",

    # Bar chart axis
    xaxis2_title="Weather Condition",
    yaxis2_title="Count"
)

fig.show()

