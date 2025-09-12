import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import numpy as np

# Load data
df = pd.read_csv("Pokemon.csv")

st.set_page_config(page_title="Pokémon Dashboard", layout="wide")
st.title("Pokémon Analytics Dashboard")

# --- Sidebar filters ---
types = df["Type 1"].unique()
selected_type = st.sidebar.selectbox("Filter by Primary Type", options=["All"] + list(types))

if selected_type != "All":
    filtered_df = df[df["Type 1"] == selected_type]
else:
    filtered_df = df

# Layout: Metrics row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Pokémon", len(filtered_df))
col2.metric("Avg Attack", round(filtered_df['Attack'].mean(), 1))
col3.metric("Avg Defense", round(filtered_df['Defense'].mean(), 1))
col4.metric("Avg Speed", round(filtered_df['Speed'].mean(), 1))

# --- Table ---
st.subheader("Pokémon Table")
st.dataframe(filtered_df)

# --- Bar chart of stats ---
st.subheader("Base Stats Distribution")
stat = st.selectbox("Choose a stat", ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"])
st.bar_chart(filtered_df.set_index("Name")[stat])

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

# --- Compare Pokémon ---
st.subheader("Compare Two Pokémon")

p1, p2 = st.columns(2)
with p1:
    pokemon1 = st.selectbox("Select first Pokémon", df["Name"].unique(), key="p1")
with p2:
    pokemon2 = st.selectbox("Select second Pokémon", df["Name"].unique(), key="p2")

if pokemon1 and pokemon2:
    stats = ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]

    data1 = df[df["Name"] == pokemon1][stats].values.flatten().tolist()
    data2 = df[df["Name"] == pokemon2][stats].values.flatten().tolist()

    # Radar chart setup
    categories = stats
    N = len(categories)

    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    data1 += data1[:1]
    data2 += data2[:1]
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))

    ax.plot(angles, data1, "o-", linewidth=2, label=pokemon1)
    ax.fill(angles, data1, alpha=0.25)

    ax.plot(angles, data2, "o-", linewidth=2, label=pokemon2)
    ax.fill(angles, data2, alpha=0.25)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories)

    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))

    st.pyplot(fig)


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

