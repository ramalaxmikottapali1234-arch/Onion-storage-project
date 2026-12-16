# Day 1 - Onion Loss Chart
import streamlit as st
import pandas as pd

st.title("Onion Loss Analysis")
st.write("Day 1 - My Own Code Push")

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr"],
    "Loss": [20, 35, 15, 40]
}
df = pd.DataFrame(data)

st.bar_chart(df, x="Month", y="Loss")
st.success("Chart added by Ramalaxmi")
