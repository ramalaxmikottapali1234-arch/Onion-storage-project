# Day 3 - Storage Days vs Onion Quality
import streamlit as st
import pandas as pd

st.title("Storage Days vs Quality")
st.write("Day 3 - My Own Code Push")

data = {
    "Storage Days": [0, 10, 20, 30, 40, 50],
    "Quality Score": [100, 90, 75, 55, 35, 20]
}
df = pd.DataFrame(data)

st.bar_chart(df, x="Storage Days", y="Quality Score")
st.error("More days = Less quality")
st.success("Chart added by Ramalaxmi - Day 3")
