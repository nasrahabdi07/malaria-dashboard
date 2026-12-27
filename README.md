# Malaria Dashboard: Kenya, Uganda and Tanzania

A web dashboard showing how malaria cases have changed since 2000.

Live site: [add your link after Step 4]

## Why I built it
[2 sentences in your own words]

## What it does
- Compares three countries on one chart
- Filters by country and year
- Shows the percentage change over time
- Lets you download the filtered data

## What the data shows
In Kenya, estimated cases fell from about 220 per 1,000 people at risk in 2000
to about 74 in 2024. [Add what you notice about Uganda and Tanzania]

## Data and limits
WHO Global Health Observatory, via the World Bank (SH.MLR.INCD.P3).
The figures are national estimates, so they do not show differences between counties.

## How to run it
pip install -r requirements.txt
python get_data.py
streamlit run app.py

## Built with
Python, pandas, Plotly, Streamlit