# Malaria Dashboard: Kenya, Uganda and Tanzania

A web dashboard showing how malaria cases have changed since 2000.

Live site: https://malaria-dashboard-cmt4zkw3ansq9ztel6sdvl.streamlit.app/

## Why I built it
I helped with the medicine stock system at a pharmacy in Nairobi, and it got me
interested in how software can support health work. I chose malaria because it is
still a serious problem in East Africa, and I wanted to make the data easy to see.

## What it does
- Compares three countries on one chart
- Filters by country and year
- Shows the percentage change over time
- Lets you download the filtered data

## What the data shows
- Kenya: estimated cases fell from about 220 per 1,000 people at risk in 2000
  to about 74 in 2024, a drop of 66%.
- Uganda: cases fell by about 45%, but it still has the highest rate of the
  three, at about 264 in 2024.
- Tanzania: cases fell by about 59% overall, but they have gone up again since
  2018, from about 111 to 137.

## Data and limits
WHO Global Health Observatory, via the World Bank (SH.MLR.INCD.P3).
The figures are national estimates, so they do not show differences between counties.

## How to run it
```
pip install -r requirements.txt
python get_data.py
streamlit run app.py
```

## Built with
Python, pandas, Plotly, Streamlit