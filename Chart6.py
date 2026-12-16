# Day 6 - Storage Method vs Loss
import streamlit as st
import pandas as pd

st.title("Storage Method vs Loss")
st.write("Day 6 - My Own Code Push")

data = {
    "Method": ["Open", "Bag", "Cold Storage", "Ventilated"],
    "Loss Percent": [50, 35, 10, 20]
}
df = pd.DataFrame(data)

st.bar_chart(df, x="Method", y="Loss Percent")
st.success("Cold Storage is best!")
st.success("Chart added by Ramalaxmi - Day 6")
