# Day 2 - Temperature vs Loss Chart
import streamlit as st
import pandas as pd

st.title("Temperature vs Onion Loss")
st.write("Day 2 - My Own Code Push")

data = {
    "Temperature": [20, 25, 30, 35, 40],
    "Loss Percent": [10, 15, 30, 45, 60]
}
df = pd.DataFrame(data)

st.line_chart(df, x="Temperature", y="Loss Percent")
st.warning("High temperature = More loss")
st.success("Chart added by Ramalaxmi - Day 2")
