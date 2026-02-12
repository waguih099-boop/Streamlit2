%%writefile app.py

import streamlit as st
import seaborn as sns
import pandas as pd

# -------------------------
# CONFIG
# -------------------------
PRENOM = "Waguih"

st.set_page_config(layout="wide")
st.title(f"📊 Data Visualizer - {PRENOM}")

# -------------------------
# DATASET SELECTION
# -------------------------

datasets = [
    "flights",
    "iris",
    "tips",
    "taxis",
    "penguins"
]

dataset_name = st.selectbox("Choisir un dataset Seaborn", datasets)

df = sns.load_dataset(dataset_name)

st.write("Aperçu du dataset :")
st.dataframe(df.head())

# -------------------------
# COLUMN SELECTION
# -------------------------

numeric_columns = df.select_dtypes(include=["float64", "int64"]).columns.tolist()

col1, col2 = st.columns(2)

with col1:
    x_col = st.selectbox("Choisir la colonne X", df.columns)

with col2:
    y_col = st.selectbox("Choisir la colonne Y", numeric_columns)

# -------------------------
# GRAPH TYPE
# -------------------------

graph_type = st.selectbox(
    "Choisir le type de graphique",
    ["scatter_chart", "bar_chart", "line_chart"]
)

st.subheader("Graphique")

if graph_type == "scatter_chart":
    st.scatter_chart(df[[x_col, y_col]])

elif graph_type == "bar_chart":
    st.bar_chart(df[[x_col, y_col]])

elif graph_type == "line_chart":
    st.line_chart(df[[x_col, y_col]])

# -------------------------
# CORRELATION MATRIX
# -------------------------

show_corr = st.checkbox("Afficher la matrice de corrélation")

if show_corr:
    st.subheader("Matrice de corrélation")
    corr = df.select_dtypes(include=["float64", "int64"]).corr()
    st.dataframe(corr)