import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load data
df = pd.read_csv("pokemon.csv")

st.set_page_config(page_title="Pokémon Dashboard", layout="wide")
st.title("Pokémon Analytics Dashboard")

# Sidebar filters
st.sidebar.header("Filters")
selected_types = st.sidebar.multiselect(
    "Select Pokémon Types:",
    options=sorted(set(df['Type 1']).union(set(df['Type 2'].dropna()))),
    default=[]
)
search_name = st.sidebar.text_input("Search Pokémon by Name")

# Apply filters
filtered_df = df.copy()
if selected_types:
    filtered_df = filtered_df[
        filtered_df['Type 1'].isin(selected_types) | filtered_df['Type 2'].isin(selected_types)
        ]
if search_name:
    filtered_df = filtered_df[filtered_df['Name'].str.contains(search_name, case=False, na=False)]

# Layout: Metrics row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Pokémon", len(filtered_df))
col2.metric("Avg Attack", round(filtered_df['Attack'].mean(), 1))
col3.metric("Avg Defense", round(filtered_df['Defense'].mean(), 1))
col4.metric("Avg Speed", round(filtered_df['Speed'].mean(), 1))

# Type distribution chart
st.subheader("Pokémon Type Distribution")
type_counts = pd.concat([filtered_df['Type 1'], filtered_df['Type 2']]).value_counts()
fig_type = px.bar(type_counts, x=type_counts.index, y=type_counts.values, labels={"x": "Type", "y": "Count"})
st.plotly_chart(fig_type, use_container_width=True)

# Scatter plot
st.subheader("Scatter Plot: Attack vs Defense")
fig_scatter = px.scatter(
    filtered_df,
    x="Attack",
    y="Defense",
    color="Type 1",
    hover_data=["Name", "HP", "Speed"]
)
st.plotly_chart(fig_scatter, use_container_width=True)

# Radar charts
st.subheader("Pokémon Stat Profiles")
selected_pokemon = st.multiselect("Select Pokémon for Stat Radar:", filtered_df['Name'].unique()[:50])

for name in selected_pokemon:
    poke = filtered_df[filtered_df['Name'] == name].iloc[0]
    stats = [poke['HP'], poke['Attack'], poke['Defense'], poke['Sp. Atk'], poke['Sp. Def'], poke['Speed']]
    categories = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']

    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(r=stats, theta=categories, fill='toself', name=name))
    fig_radar.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 200])), showlegend=True)
    st.plotly_chart(fig_radar, use_container_width=True)

# Add CSS for hover effects and fade-in animation
st.markdown("""
    <style>
        .poke-card {
            border: 1px solid #ccc;
            border-radius: 10px;
            padding: 15px;
            margin: 10px;
            text-align: center;
            transition: transform 0.3s, box-shadow 0.3s, opacity 1s;
            opacity: 0;
            animation: fadeIn 1s forwards;
        }
        .poke-card:hover {
            transform: scale(1.05);
            box-shadow: 0 8px 20px rgba(0,0,0,0.3);
        }
        @keyframes fadeIn {
            to { opacity: 1; }
        }
    </style>
""", unsafe_allow_html=True)

# Profile cards
st.subheader("Pokémon Profiles")
cols = st.columns(3)

def render_profile_card(poke):
    st.markdown(f"""
        <div class='poke-card'>
            <h4>{poke['Name']}</h4>
            <p><b>Type:</b> {poke['Type 1']} {poke['Type 2'] if pd.notna(poke['Type 2']) else ''}</p>
            <p><b>HP:</b> {poke['HP']} | <b>Attack:</b> {poke['Attack']} | <b>Defense:</b> {poke['Defense']}</p>
            <p><b>Sp. Atk:</b> {poke['Sp. Atk']} | <b>Sp. Def:</b> {poke['Sp. Def']} | <b>Speed:</b> {poke['Speed']}</p>
        </div>
    """, unsafe_allow_html=True)

for idx, (_, row) in enumerate(filtered_df.head(9).iterrows()):
    with cols[idx % 3]:
        render_profile_card(row)
