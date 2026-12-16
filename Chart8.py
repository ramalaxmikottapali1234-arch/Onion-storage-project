# Day 8 - Final - Onion Loss Summary
import streamlit as st
import pandas as pd

st.title("Final Summary - Onion Loss")
st.write("Day 8 - My Own Code Push - Final Day")

data = {
    "Stage": ["Harvest", "Transport", "Storage", "Market"],
    "Loss Percent": [5, 15, 30, 10]
}
df = pd.DataFrame(data)

st.bar_chart(df, x="Stage", y="Loss Percent")
st.success("8 Days Challenge Completed by Ramalaxmi!")
st.balloons()
