import streamlit as st
import pandas as pd

# Title of the app
st.title("Interactive Streamlit App")

# Sidebar for user input
st.sidebar.header("User Input")
n = st.sidebar.slider("Number of data points", 10, 100, 50)

# Generate sample data
data = pd.DataFrame({
    "x": range(n),
    "y": [i**2 for i in range(n)]
})

# Display the data
st.write("Sample Data:", data)

# Checkbox to show plot
if st.checkbox("Show Plot"):
    st.line_chart(data.set_index("x"))