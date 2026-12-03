import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
import random

st.set_page_config(page_title="Graph Matrix App", page_icon="📊", layout="wide")

st.title("📊 Graph Visualization & Adjacency Matrix")
st.markdown("Generate a simple undirected graph to inspect its **visual layout**, **node degrees**, and **adjacency matrix**.")

# Sidebar controls
st.sidebar.header("Graph Settings")
num_nodes = st.sidebar.slider("Number of Nodes (V)", min_value=2, max_value=15, value=5)

max_edges = (num_nodes * (num_nodes - 1)) // 2
default_edges = min(6, max_edges)
num_edges = st.sidebar.slider(
    f"Number of Edges (E) [Max: {max_edges}]",
    min_value=0,
    max_value=max_edges,
    value=default_edges
)

seed = st.sidebar.number_input("Random Seed (change for a new layout)", min_value=1, value=42, step=1)

# Generate simple random graph
random.seed(seed)
G = nx.gnm_random_graph(n=num_nodes, m=num_edges, seed=seed)

# Relabel nodes from 0..n-1 to V1..Vn for cleaner mathematical notation
mapping = {i: f"V{i+1}" for i in range(num_nodes)}
G = nx.relabel_nodes(G, mapping)

col1, col2 = st.columns([1.2, 1])

with col1:
    st.subheader("Graph Visualization")
    fig, ax = plt.subplots(figsize=(6, 5))
    pos = nx.spring_layout(G, seed=seed)
    nx.draw(
        G, pos, ax=ax,
        with_labels=True,
        node_color="#4F8BF9",
        node_size=900,
        font_color="white",
        font_weight="bold",
        edge_color="#555555",
        width=2
    )
    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.subheader("Graph Properties")
    degrees = dict(G.degree())
    degree_df = pd.DataFrame({
        "Node": list(degrees.keys()),
        "Degree deg(v)": list(degrees.values())
    })
    st.dataframe(degree_df, use_container_width=True, hide_index=True)

    # Discrete Math Theorem Check: Handshaking Lemma
    total_degree = sum(degrees.values())
    st.info(
        f"**Handshaking Lemma Check:**\n\n"
        f"$\\sum \\deg(v) = {total_degree}$ and $2|E| = 2 \\times {num_edges} = {2 * num_edges}$"
    )
    st.write(f"**Connected Graph?** {'✅ Yes' if nx.is_connected(G) else '❌ No'}")

st.divider()

# Adjacency Matrix
st.subheader("Adjacency Matrix ($A$)")
st.markdown("Entry $A_{ij} = 1$ if there is an edge between node $i$ and node $j$, and $0$ otherwise.")

adj_matrix = nx.to_numpy_array(G, dtype=int)
node_labels = list(G.nodes())
adj_df = pd.DataFrame(adj_matrix, index=node_labels, columns=node_labels)
st.dataframe(adj_df, use_container_width=True)