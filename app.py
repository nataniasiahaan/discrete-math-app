import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
import random
import folium
from streamlit_folium import st_folium
import math

# Must be the first Streamlit command
st.set_page_config(
    page_title="Discrete Math Project - Actuarial Science Class 2",
    page_icon="🕸️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar Navigation
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio(
    "Choose a tool:",
    ["🏠 Home", "📊 Graph Matrix App", "🗺️ Java Route Finder"]
)
st.sidebar.divider()

# ==========================================
# PAGE 1: HOME & TEAM INTRODUCTION
# ==========================================
if page == "🏠 Home":
    st.title("🕸️ Discrete Mathematics Final Project")
    st.markdown("### Actuarial Science — Class 2 (Batch 2026)")
    st.divider()

    st.subheader("👥 Meet Our Team")
    st.write("This web application was created by students of **Actuarial Science Class 2, Batch 2026**:")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("""
        **Natania Jessica Basaria Siahaan (021202600040)**  
        *Actuarial Science — Class 2*  
        Batch 2026
        """)
    with col2:
        st.info("""
        **Mitchell Mafa (021202600002)**  
        *Actuarial Science — Class 2*  
        Batch 2026
        """)
    with col3:
        st.info("""
        **Kayyisah Ramadhani (021202600045)**  
        *Actuarial Science — Class 2*  
        Batch 2026
        """)

    st.divider()

    st.subheader("📌 Project Overview")
    st.markdown("""
    Welcome to our Discrete Mathematics final exam project! Use the **Navigation** menu in the left sidebar to switch between tools:

    1. **📊 Graph Matrix App**  
       Generate simple undirected graphs by choosing the number of vertices ($V$) and edges ($E$), inspect node degrees, verify the **Handshaking Lemma** ($\\sum \\deg(v) = 2|E|$), and view the **Adjacency Matrix**.

    2. **🗺️ Java Route Finder**  
       Explore a city network across Java Island and calculate the shortest route between two cities using **Dijkstra's Algorithm** and the **Haversine distance formula**.
    """)

# ==========================================
# PAGE 2: GRAPH MATRIX APP
# ==========================================
elif page == "📊 Graph Matrix App":
    st.title("📊 Graph Visualization & Adjacency Matrix")
    st.markdown("Generate a simple undirected graph to inspect its **visual layout**, **node degrees**, and **adjacency matrix**.")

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

    random.seed(seed)
    G = nx.gnm_random_graph(n=num_nodes, m=num_edges, seed=seed)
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

        total_degree = sum(degrees.values())
        st.info(
            f"**Handshaking Lemma Check:**\n\n"
            f"$\\sum \\deg(v) = {total_degree}$ and $2|E| = 2 \\times {num_edges} = {2 * num_edges}$"
        )
        st.write(f"**Connected Graph?** {'✅ Yes' if nx.is_connected(G) else '❌ No'}")

    st.divider()

    st.subheader("Adjacency Matrix ($A$)")
    st.markdown("Entry $A_{ij} = 1$ if there is an edge between node $i$ and node $j$, and $0$ otherwise.")
    adj_matrix = nx.to_numpy_array(G, dtype=int)
    node_labels = list(G.nodes())
    adj_df = pd.DataFrame(adj_matrix, index=node_labels, columns=node_labels)
    st.dataframe(adj_df, use_container_width=True)

# ==========================================
# PAGE 3: JAVA ROUTE FINDER
# ==========================================
elif page == "🗺️ Java Route Finder":
    st.title("🗺️ Java Island Shortest Route Finder")
    st.markdown("Finds the shortest path between cities in Java Island using **Dijkstra's Algorithm** and **Haversine distance**.")

    CITIES = {
        "Serang": (-6.1104, 106.1640),
        "Jakarta": (-6.2088, 106.8456),
        "Bogor": (-6.5971, 106.8060),
        "Bandung": (-6.9175, 107.6191),
        "Cirebon": (-6.7320, 108.5523),
        "Purwokerto": (-7.4243, 109.2396),
        "Semarang": (-6.9667, 110.4167),
        "Yogyakarta": (-7.7956, 110.3695),
        "Surakarta": (-7.5755, 110.8243),
        "Madiun": (-7.6298, 111.5239),
        "Surabaya": (-7.2575, 112.7521),
        "Malang": (-7.9666, 112.6326),
        "Banyuwangi": (-8.2192, 114.3691),
    }

    EDGES = [
        ("Serang", "Jakarta"),
        ("Jakarta", "Bogor"),
        ("Jakarta", "Cirebon"),
        ("Bogor", "Bandung"),
        ("Bandung", "Cirebon"),
        ("Bandung", "Purwokerto"),
        ("Cirebon", "Purwokerto"),
        ("Cirebon", "Semarang"),
        ("Purwokerto", "Yogyakarta"),
        ("Purwokerto", "Semarang"),
        ("Semarang", "Yogyakarta"),
        ("Semarang", "Surakarta"),
        ("Semarang", "Surabaya"),
        ("Yogyakarta", "Surakarta"),
        ("Surakarta", "Madiun"),
        ("Madiun", "Surabaya"),
        ("Madiun", "Malang"),
        ("Surabaya", "Malang"),
        ("Surabaya", "Banyuwangi"),
        ("Malang", "Banyuwangi"),
    ]

    def haversine(coord1, coord2):
        R = 6371.0
        lat1, lon1 = math.radians(coord1[0]), math.radians(coord1[1])
        lat2, lon2 = math.radians(coord2[0]), math.radians(coord2[1])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
        c = 2 * math.asin(math.sqrt(a))
        return round(R * c, 2)

    G = nx.Graph()
    for city, coords in CITIES.items():
        G.add_node(city, pos=coords)
    for u, v in EDGES:
        dist = haversine(CITIES[u], CITIES[v])
        G.add_edge(u, v, weight=dist)

    st.sidebar.header("Route Selection")
    city_list = list(CITIES.keys())
    start_city = st.sidebar.selectbox("Start City", city_list, index=city_list.index("Jakarta"))
    end_city = st.sidebar.selectbox("Destination City", city_list, index=city_list.index("Surabaya"))

    shortest_path = nx.dijkstra_path(G, source=start_city, target=end_city, weight="weight")
    total_distance = nx.dijkstra_path_length(G, source=start_city, target=end_city, weight="weight")

    col1, col2 = st.columns([2, 1])

    with col1:
        m = folium.Map(location=[-7.3, 110.0], zoom_start=7)

        for u, v in G.edges():
            folium.PolyLine(
                locations=[CITIES[u], CITIES[v]],
                color="gray",
                weight=2,
                opacity=0.5,
                dash_array="5, 5"
            ).add_to(m)

        path_edges = list(zip(shortest_path, shortest_path[1:]))
        for u, v in path_edges:
            folium.PolyLine(
                locations=[CITIES[u], CITIES[v]],
                color="red",
                weight=5,
                opacity=0.9,
                tooltip=f"{u} → {v}: {G[u][v]['weight']} km"
            ).add_to(m)

        for city, coords in CITIES.items():
            if city == start_city:
                icon_color = "green"
            elif city == end_city:
                icon_color = "red"
            elif city in shortest_path:
                icon_color = "orange"
            else:
                icon_color = "blue"

            folium.Marker(
                location=coords,
                popup=city,
                tooltip=city,
                icon=folium.Icon(color=icon_color, icon="info-sign")
            ).add_to(m)

        st_folium(m, width=750, height=500, returned_objects=[])

    with col2:
        st.subheader("Shortest Path Result")
        st.metric("Total Distance", f"{total_distance:.2f} km")
        st.markdown("**Route Sequence:**")
        for idx, city in enumerate(shortest_path):
            if idx < len(shortest_path) - 1:
                next_city = shortest_path[idx + 1]
                seg_dist = G[city][next_city]["weight"]
                st.write(f"{idx + 1}. **{city}** → {next_city} *({seg_dist} km)*")
            else:
                st.write(f"{idx + 1}. **{city}** *(Destination)*")
