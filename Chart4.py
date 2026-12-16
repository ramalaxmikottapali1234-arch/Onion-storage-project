# Day 4 - Humidity vs Onion Loss
import streamlit as st
import pandas as pd

st.title("Humidity vs Onion Loss")
st.write("Day 4 - My Own Code Push")

data = {
    "Humidity": [40, 50, 60, 70, 80, 90],
    "Loss Percent": [5, 10, 18, 30, 45, 65]
}
df = pd.DataFrame(data)

st.area_chart(df, x="Humidity", y="Loss Percent")
st.warning("High humidity = More rot")
st.success("Chart added by Ramalaxmi - Day 4")
