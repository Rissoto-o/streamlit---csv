import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Simple data dashboard")

uploaded_file = st.file_uploader("Upload file csv", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Data preview")
    st.write(df.head())

    st.subheader("Data summary")
    st.write(df.describe(include="all"))

    st.subheader("Data filter")
    columns = df.columns.tolist()
    selected_columns = st.selectbox("Select columns to filter by", columns)
    unique_values = df[selected_columns].unique()
    selected_values  = st.selectbox("Select values to filter", unique_values)

    filtred_df = df[df[selected_columns] == selected_values]
    st.write(filtred_df)

    st.subheader("Plot Data")
    x_column = st.selectbox("Select x column", columns)
    y_column = st.selectbox("Select y column", columns)

    if st.button("Generate plot"):
        st.line_chart(filtred_df.set_index(x_column)[y_column])
else:
    st.subheader("Wainting uploaded file....<3")


