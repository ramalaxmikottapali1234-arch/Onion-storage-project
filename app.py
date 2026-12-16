import streamlit as st
import pandas as pd

st.title("Onion Storage Project")
st.write("Storage Loss - 4% Per Month")

st.write("Onion Storage Loss - 4% Per Month")
storage = pd.DataFrame({
"Month": [0, 1, 2, 3],
"Onion Kg": [1000, 960, 921, 884]
})
st.line_chart(storage.set_index("Month"))
st.write("1000 Kg - 3 Nela Tarvatha - 884 Kg Avuthundhi")
