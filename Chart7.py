# Day 7 - Onion Weight Loss Over Time
import streamlit as st
import pandas as pd

st.title("Weight Loss Over Time")
st.write("Day 7 - My Own Code Push")

data = {
    "Week": [1, 2, 3, 4, 5, 6],
    "Weight Kg": [100, 95, 88, 80, 70, 60]
}
df = pd.DataFrame(data)

st.line_chart(df, x="Week", y="Weight Kg")
st.warning("Weight reduces every week")
st.success("Chart added by Ramalaxmi - Day 7")
