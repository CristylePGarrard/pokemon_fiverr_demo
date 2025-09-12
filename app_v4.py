import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load data
df = pd.read_csv("Pokemon.csv")

st.title("Pokémon Dashboard")

# --- Sidebar filters ---
types = df["Type 1"].unique()
selected_type = st.sidebar.selectbox("Filter by Primary Type", options=["All"] + list(types))

if selected_type != "All":
    filtered_df = df[df["Type 1"] == selected_type]
else:
    filtered_df = df

# --- Table ---
st.subheader("Pokémon Table")
st.dataframe(filtered_df)

# --- Bar chart of stats ---
st.subheader("Base Stats Distribution")
stat = st.selectbox("Choose a stat", ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"])
st.bar_chart(filtered_df.set_index("Name")[stat])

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
