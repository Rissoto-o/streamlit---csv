import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Simple data dashboard")

uploaded_file = st.file_uploader("Upload file csv", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Data preview")
    st.write(df.head())
    

