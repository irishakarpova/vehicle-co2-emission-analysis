import streamlit as st
from emission.spark.spark_reader import read_csv

st.set_page_config(page_title="Emission Dataset Explorer", layout="wide")

st.title("Vehicle CO₂ Emission Dataset")

path = st.text_input(
    "Dataset path",
    "/Users/irisha/Library/CloudStorage/GoogleDrive-irisha.karpova@gmail.com/My Drive/emission/data.csv"
)

if st.button("Load data"):
    with st.spinner("Reading data with Spark..."):
        df = read_csv(path)

    st.success("Data loaded")

    st.write("### Schema")
    st.text(df.printSchema())

    st.write("### Sample rows")
    st.dataframe(df.limit(50).toPandas())
