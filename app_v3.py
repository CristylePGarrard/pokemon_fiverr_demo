import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_csv("pokemon.csv")

# Sidebar header
st.sidebar.header("Pokémon Comparison")

# Split into two columns for side-by-side comparison
col1, col2 = st.columns(2)

# Function to render a Pokémon chart in a given column
def render_pokemon_chart(col, label):
    with col:
        st.subheader(label)

        # Select Pokémon name
        pokemon_name = st.selectbox(f"Choose {label}", df['Name'].unique())

        # Filter available generations for that Pokémon
        gens_for_pokemon = df[df['Name'] == pokemon_name]['Generation'].unique()
        generation = st.selectbox(f"Select Generation for {pokemon_name}", gens_for_pokemon)

        # Get the right row
        poke_data = df[(df['Name'] == pokemon_name) & (df['Generation'] == generation)].iloc[0]

        # Stats to display
        stats = ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]

        # Build radar chart
        fig = px.line_polar(
            r=poke_data[stats].values,
            theta=stats,
            line_close=True,
            title=f"{pokemon_name} (Gen {generation}) Stats"
        )
        fig.update_traces(fill="toself")
        st.plotly_chart(fig, use_container_width=True)

# Render charts in both columns
render_pokemon_chart(col1, "Pokémon 1")
render_pokemon_chart(col2, "Pokémon 2")
