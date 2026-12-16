# Day 5 - Onion Price vs Month
import streamlit as st
import pandas as pd

st.title("Onion Price vs Month")
st.write("Day 5 - My Own Code Push")

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Price": [20, 25, 30, 45, 60, 40]
}
df = pd.DataFrame(data)

st.line_chart(df, x="Month", y="Price")
st.info("Price changes with season")
st.success("Chart added by Ramalaxmi - Day 5")
