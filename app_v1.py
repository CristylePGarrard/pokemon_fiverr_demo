import streamlit as st
import pandas as pd

st.title("Pokémon Explorer")

# Load the data
df = pd.read_csv("Pokemon.csv")

st.write("Here’s a preview of the dataset:")
st.dataframe(df.head())


# Sidebar filters
st.sidebar.header("Filters")

types = df['Type 1'].unique()
selected_type = st.sidebar.multiselect("Select Pokémon Type", types, default=types)

gens = sorted(df['Generation'].unique())
selected_gen = st.sidebar.multiselect("Select Generation", gens, default=gens)

# Apply filters
filtered_df = df[
    (df['Type 1'].isin(selected_type)) &
    (df['Generation'].isin(selected_gen))
    ]

st.write(f"Showing {len(filtered_df)} Pokémon")
st.dataframe(filtered_df)

import altair as alt

st.subheader("Pokémon by Type")
chart = alt.Chart(filtered_df).mark_bar().encode(
    x='Type 1',
    y='count()',
    color='Type 1'
)
st.altair_chart(chart, use_container_width=True)


search_name = st.text_input("Search Pokémon by name")
if search_name:
    result = df[df['Name'].str.contains(search_name, case=False, na=False)]
    st.dataframe(result)

