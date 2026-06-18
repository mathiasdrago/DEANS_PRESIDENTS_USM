import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

st.set_page_config(layout="wide")
st.title("USM deans and president lists")

# Sidebar
type = st.sidebar.selectbox("List", ["deans", "presidents"])
semester = st.sidebar.selectbox("Semester", ["fall", "spring", "summer"])
year = st.sidebar.selectbox("Year", ["2023", "2024", "2025"])

csv_filename = f"{type}_{year}_{semester}_+_country.csv"
csv_path = os.path.join(DATA_DIR, csv_filename)

if not os.path.exists(csv_path):
    csv_path = os.path.join(BASE_DIR, csv_filename)

if os.path.exists(csv_path):
    df = pd.read_csv(csv_path)
    counts = df['Country'].value_counts().reset_index()
    counts.columns = ['country', 'count']
    counts['log'] = np.log10(counts['count'])

    fig = px.choropleth(
        counts,
        locations='country',
        locationmode='country names',
        color='log',
        color_continuous_scale='Viridis',
        title=f"{type.title()} {semester.title()} {year}"
    )
    fig.update_layout(
        geo_showframe=False,
        autosize=True,
        height=850,
    )
    fig.update_traces(
        customdata=counts[['count']].to_numpy(),
        hovertemplate='Country=%{location}<br>Students=%{customdata[0]}<extra></extra>'
    )
    st.plotly_chart(fig, width="stretch")
else:
    st.warning("Run transform.py first to generate data.")