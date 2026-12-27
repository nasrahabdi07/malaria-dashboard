import pandas as pd
import plotly.express as px
import streamlit as st

RATE = "Cases per 1,000"

st.set_page_config(page_title="Malaria Dashboard", layout="wide")
df = pd.read_csv("malaria.csv")

st.title("Malaria in Kenya, Uganda and Tanzania")
st.write("New malaria cases each year for every 1,000 people at risk.")

all_countries = sorted(df["Country"].unique())
first_year = int(df["Year"].min())
last_year = int(df["Year"].max())

st.sidebar.header("Filters")
countries = st.sidebar.multiselect("Countries", all_countries, default=all_countries)
years = st.sidebar.slider("Years", first_year, last_year, (first_year, last_year))

filtered = df[df["Country"].isin(countries) & df["Year"].between(years[0], years[1])]

if filtered.empty:
    st.warning("Please choose at least one country.")
    st.stop()


st.subheader(f"Cases per 1,000 people at risk in {years[1]}")
columns = st.columns(len(countries))

for column, country in zip(columns, countries):
    data = filtered[filtered["Country"] == country].sort_values("Year")
    start = data.iloc[0]
    end = data.iloc[-1]
    change = (end[RATE] - start[RATE]) / start[RATE] * 100
    column.metric(
        country,
        f"{end[RATE]:.0f}",
        f"{change:.0f}% since {start['Year']}",
        delta_color="inverse",
    )

st.subheader("How it changed over time")
chart = px.line(filtered, x="Year", y=RATE, color="Country", markers=True)
chart.update_yaxes(rangemode="tozero")
st.plotly_chart(chart)

st.subheader("The data")
st.dataframe(filtered, hide_index=True)
st.download_button(
    "Download as CSV",
    filtered.to_csv(index=False),
    file_name="malaria_filtered.csv",
    mime="text/csv",
)

st.caption(
    "Source: WHO Global Health Observatory, via the World Bank "
    "(indicator SH.MLR.INCD.P3). These figures are estimates, not exact counts."
)
