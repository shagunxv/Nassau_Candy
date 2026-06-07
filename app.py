import streamlit as st
import pandas as pd

from src.preprocessing import load_data

df = load_data(
    "data/Nassau Candy Distributor.csv"
)

st.title(
    "Factory Optimization Dashboard"
)

product = st.selectbox(

    "Product",
    sorted(
        df["Product Name"].unique()
    )
)

region = st.selectbox(

    "Region",
    sorted(
        df["Region"].unique()
    )
)

ship_mode = st.selectbox(

    "Ship Mode",
    sorted(
        df["Ship Mode"].unique()
    )
)

st.subheader(
    "Current Product Statistics"
)

filtered = df[
    df["Product Name"] == product
]

col1,col2,col3 = st.columns(3)

col1.metric(

    "Avg Lead Time",
    round(
        filtered["Lead_Time"]
        .mean(),
        2
    )
)

col2.metric(

    "Avg Profit",
    round(
        filtered["Gross Profit"]
        .mean(),
        2
    )
)

col3.metric(

    "Orders",
    len(filtered)
)

st.subheader(
    "Historical Data"
)

st.dataframe(filtered)