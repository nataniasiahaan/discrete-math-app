import streamlit as st
import networkx as nx
import folium
from streamlit_folium import st_folium
import math

st.set_page_config(page_title="Java Route Finder", page_icon="🗺️", layout="wide")

st.title("🗺️ Java Island Shortest Route Finder")
st.markdown("Finds the shortest path between cities in Java Island using **Dijkstra's Algorithm** and **Haversine distance**.")

# 1. Define Cities (Nodes) with Latitude & Longitude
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

# 2. Define Road Connections (Edges)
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

# 3. Haversine Formula to compute distance in kilometers
def haversine(coord1, coord2):
    R = 6371.0  # Earth's radius in km
    lat1, lon1 = math.radians(coord1[0]), math.radians(coord1[1])
    lat2, lon2 = math.radians(coord2[0]), math.radians(coord2[1])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
    c = 2 * math.asin(math.sqrt(a))
    return round(R * c, 2)

# 4. Build Weighted Graph
G = nx.Graph()
for city, coords in CITIES.items():
    G.add_node(city, pos=coords)

for u, v in EDGES:
    dist = haversine(CITIES[u], CITIES[v])
    G.add_edge(u, v, weight=dist)

# Sidebar Controls
st.sidebar.header("Route Selection")
city_list = list(CITIES.keys())
start_city = st.sidebar.selectbox("Start City", city_list, index=city_list.index("Jakarta"))
end_city = st.sidebar.selectbox("Destination City", city_list, index=city_list.index("Surabaya"))

# Compute Shortest Path using Dijkstra's Algorithm
shortest_path = nx.dijkstra_path(G, source=start_city, target=end_city, weight="weight")
total_distance = nx.dijkstra_path_length(G, source=start_city, target=end_city, weight="weight")

# Layout
col1, col2 = st.columns([2, 1])

with col1:
    # Center map on Java Island
    m = folium.Map(location=[-7.3, 110.0], zoom_start=7)

    # Draw all available connections in light gray
    for u, v in G.edges():
        folium.PolyLine(
            locations=[CITIES[u], CITIES[v]],
            color="gray",
            weight=2,
            opacity=0.5,
            dash_array="5, 5"
        ).add_to(m)

    # Highlight the shortest path in red
    path_edges = list(zip(shortest_path, shortest_path[1:]))
    for u, v in path_edges:
        folium.PolyLine(
            locations=[CITIES[u], CITIES[v]],
            color="red",
            weight=5,
            opacity=0.9,
            tooltip=f"{u} → {v}: {G[u][v]['weight']} km"
        ).add_to(m)

    # Add city markers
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