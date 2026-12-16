st.write("Onion Storage Loss - 4% Per Month")
storage = pd.DataFrame({
"Month": [0, 1, 2, 3],
"Onion Kg": [1000, 960, 921, 884]
})
st.line_chart(storage.set_index("Month"))
