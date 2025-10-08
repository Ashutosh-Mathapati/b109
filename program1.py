import numpy as np
import pandas as pd
import streamlit as st

st.title("First page")
st.write("This is the first page")

df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})

## Display the Dataframe
st.write("Here is the dataframe")
st.write(df)