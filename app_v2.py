import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Load data
df = pd.read_csv("Pokemon.csv")

st.title("Pokémon Explorer")

# Sidebar filters
st.sidebar.header("Filters")
gen_filter = st.sidebar.multiselect("Select Generation", options=df['Generation'].unique(), default=df['Generation'].unique())
type_filter = st.sidebar.multiselect("Select Type 1", options=df['Type 1'].unique(), default=df['Type 1'].unique())

filtered_df = df[(df['Generation'].isin(gen_filter)) & (df['Type 1'].isin(type_filter))]

st.dataframe(filtered_df)

# --- Pokémon Comparison ---
st.header("Compare Two Pokémon")

col1, col2 = st.columns(2)

with col1:
    poke1 = st.selectbox("Choose Pokémon 1", options=df['Name'].unique())

with col2:
    poke2 = st.selectbox("Choose Pokémon 2", options=df['Name'].unique())

# Radar chart for comparison
if poke1 and poke2:
    stats = ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]

    p1_data = df[df['Name'] == poke1][stats].values.flatten().tolist()
    p2_data = df[df['Name'] == poke2][stats].values.flatten().tolist()

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=p1_data,
        theta=stats,
        fill='toself',
        name=poke1
    ))

    fig.add_trace(go.Scatterpolar(
        r=p2_data,
        theta=stats,
        fill='toself',
        name=poke2
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, max(df[stats].max())])
        ),
        showlegend=True
    )

    st.plotly_chart(fig, use_container_width=True)
