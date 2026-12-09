import math
import random

import folium
import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Must be the first Streamlit command
st.set_page_config(
    page_title="Discrete Math Project - Actuarial Science Class 2",
    page_icon="🕸️",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#0A192F"
NAVY_MID = "#1B3A6B"
CREAM = "#FAF8F5"
PARCHMENT = "#FDFBF7"
BORDER = "#E6DEC8"
TEAL = "#0E7C86"
TEAL_LIGHT = "#E0F5F2"
AMBER = "#D97706"

# ==========================================
# THEME (navy / cream / teal)
# ==========================================
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Instrument+Sans:wght@400;600&family=JetBrains+Mono:wght@400;600&display=swap');
html, body, [class*="css"], .stMarkdown, p, li, label {{ font-family: 'Instrument Sans', sans-serif; }}
.stApp {{ background: {CREAM}; color: {NAVY}; }}
h1, h2, h3 {{ font-family: 'Playfair Display', serif !important; color: {NAVY} !important; letter-spacing: -0.02em; }}
h1 em, h2 em {{ color: {TEAL}; }}
section[data-testid="stSidebar"] {{ background: {NAVY}; }}
section[data-testid="stSidebar"] * {{ color: #F4EFE6 !important; }}
section[data-testid="stSidebar"] input, section[data-testid="stSidebar"] [data-baseweb="select"] * {{ color: {NAVY} !important; }}
.kicker {{ font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; letter-spacing: 0.18em; text-transform: uppercase; color: {TEAL}; font-weight: 600; }}
.lede {{ font-size: 1.08rem; line-height: 1.7; color: rgba(15,36,68,0.7); max-width: 760px; }}
.card {{ background: {PARCHMENT}; border: 1px solid {BORDER}; border-radius: 16px; padding: 1.2rem 1.3rem; box-shadow: 0 4px 20px rgba(10,25,47,0.04); height: 100%; }}
.card h4 {{ font-family: 'Playfair Display', serif; color: {NAVY}; margin: 0.4rem 0 0.3rem 0; font-size: 1.25rem; }}
.card p {{ color: rgba(15,36,68,0.65); font-size: 0.9rem; margin: 0; }}
.card-dark {{ background: {NAVY}; border-color: {NAVY}; }}
.card-dark h4, .card-dark p {{ color: #F4EFE6 !important; }}
.formula {{ border-left: 4px solid {TEAL}; background: #F4EFE6; border-radius: 0 12px 12px 0; padding: 0.9rem 1.1rem; color: {NAVY}; }}
.notice {{ background: {TEAL_LIGHT}; border: 1px solid rgba(2,128,144,0.2); border-radius: 14px; padding: 0.9rem 1.1rem; color: #0F4C5C; font-size: 0.92rem; }}
.banner {{ background: {NAVY}; border-radius: 22px; padding: 1.8rem 2rem; color: #F4EFE6; }}
.banner h3 {{ color: #F4EFE6 !important; }}
.banner p {{ color: rgba(244,239,230,0.7); }}
div[data-testid="stMetric"] {{ background: {PARCHMENT}; border: 1px solid {BORDER}; border-radius: 14px; padding: 0.8rem 1rem; }}
div[data-testid="stMetricValue"] {{ font-family: 'JetBrains Mono', monospace; color: {NAVY}; }}
.stButton > button {{ background: {TEAL}; color: white; border: none; border-radius: 10px; font-weight: 600; }}
.stButton > button:hover {{ background: #0F4C5C; color: white; }}
.chip {{ display: inline-block; font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; background: white; border: 1px solid {BORDER}; border-radius: 8px; padding: 0.2rem 0.55rem; margin: 0.15rem; color: {NAVY}; }}
</style>
""",
    unsafe_allow_html=True,
)


def page_header(kicker: str, title: str, lede: str) -> None:
    st.markdown(f'<div class="kicker">{kicker}</div>', unsafe_allow_html=True)
    st.markdown(f"# {title}", unsafe_allow_html=True)
    st.markdown(f'<p class="lede">{lede}</p>', unsafe_allow_html=True)


# Sidebar Navigation
st.sidebar.markdown("## 🕸️ Graph & Risk Lab")
st.sidebar.caption("Discrete Mathematics · Batch 2026")
page = st.sidebar.radio(
    "Choose a tool:",
    ["🏠 Home", "📊 Graph Matrix App", "🗺️ Java Route Finder", "🧠 GNN Lab"],
)
st.sidebar.divider()

# ==========================================
# PAGE 1: HOME & TEAM INTRODUCTION
# ==========================================
if page == "🏠 Home":
    page_header(
        "Actuarial Science · Class 2 · Batch 2026",
        "Where discrete structures become <em>living systems.</em>",
        "Our Discrete Mathematics final project connects graph theory, geographic optimization, "
        "and graph neural networks to the language of actuarial risk.",
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Interactive tools", "4")
    c2.metric("Java cities", "13")
    c3.metric("GNN features", "6")

    st.markdown("### Meet our team")
    cols = st.columns(3)
    for i, name in enumerate(["Natania Jessica Basaria Siahaan", "Mitchell Mafa", "Kayyi"]):
        cols[i].markdown(
            f'<div class="card"><div class="kicker">0{i + 1}</div><h4>{name}</h4>'
            f"<p>Actuarial Science · Class 2 · Batch 2026</p></div>",
            unsafe_allow_html=True,
        )

    st.markdown("### The project in three moves")
    tools = [
        ("01 / Structure", "📊 Graph Matrix App", "Generate simple undirected graphs, inspect degrees, verify the Handshaking Lemma, and read the adjacency matrix.", ""),
        ("02 / Algorithm", "🗺️ Java Route Finder", "Find the shortest route between Java cities with Dijkstra's Algorithm and Haversine distances.", "card-dark"),
        ("03 / Application", "🧠 GNN Lab", "Watch borrower information pass through a financial network before a credit-risk class is predicted.", ""),
    ]
    cols = st.columns(3)
    for col, (kicker, title, desc, extra) in zip(cols, tools):
        col.markdown(
            f'<div class="card {extra}"><div class="kicker">{kicker}</div><h4>{title}</h4><p>{desc}</p></div>',
            unsafe_allow_html=True,
        )
    st.caption("Use the navigation menu in the left sidebar to open a tool.")

    st.markdown(
        '<div class="banner"><div class="kicker" style="color:#5EEAD4">Why this matters</div>'
        "<h3>Networks are how risk finds its neighbors.</h3>"
        "<p>From insurance risk pooling and contagion models to telematics routing, actuarial work "
        "increasingly asks us to reason about connected systems — not isolated data points.</p></div>",
        unsafe_allow_html=True,
    )

# ==========================================
# PAGE 2: GRAPH MATRIX APP
# ==========================================
elif page == "📊 Graph Matrix App":
    page_header(
        "Tool 01 / Graph Theory",
        "Graph Matrix <em>App</em>",
        "Build a simple undirected graph, then inspect the structure hiding inside its picture: "
        "degrees, connectivity, and the adjacency matrix.",
    )

    st.sidebar.header("Graph Settings")
    num_nodes = st.sidebar.slider("Number of Nodes (V)", min_value=2, max_value=15, value=5)
    max_edges = (num_nodes * (num_nodes - 1)) // 2
    num_edges = st.sidebar.slider(
        f"Number of Edges (E) [Max: {max_edges}]", min_value=0, max_value=max_edges, value=min(6, max_edges)
    )
    seed = st.sidebar.number_input("Random Seed (change for a new layout)", min_value=1, value=42, step=1)

    random.seed(seed)
    G = nx.gnm_random_graph(n=num_nodes, m=num_edges, seed=seed)
    G = nx.relabel_nodes(G, {i: f"V{i + 1}" for i in range(num_nodes)})
    degrees = dict(G.degree())
    total_degree = sum(degrees.values())
    components = nx.number_connected_components(G)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Vertices |V|", num_nodes)
    m2.metric("Edges |E|", num_edges)
    m3.metric("Max degree Δ(G)", max(degrees.values()) if degrees else 0)
    m4.metric("Components", components)

    tab_graph, tab_matrix, tab_degree = st.tabs(["Graph canvas", "Adjacency matrix", "Degree table"])

    with tab_graph:
        col1, col2 = st.columns([1.3, 1])
        with col1:
            fig, ax = plt.subplots(figsize=(6, 5))
            fig.patch.set_facecolor(PARCHMENT)
            ax.set_facecolor(PARCHMENT)
            pos = nx.spring_layout(G, seed=seed)
            nx.draw(
                G, pos, ax=ax, with_labels=True, node_color=TEAL, node_size=900,
                font_color="white", font_weight="bold", edge_color=NAVY_MID, width=2,
                edgecolors="white", linewidths=2,
            )
            st.pyplot(fig)
            plt.close(fig)
        with col2:
            st.markdown(
                f'<div class="formula"><b>Handshaking Lemma ✓</b><br>'
                f"Σ deg(v) = {total_degree} and 2|E| = 2 × {num_edges} = {2 * num_edges}.<br>"
                f"<small>Every edge contributes exactly two endpoints.</small></div>",
                unsafe_allow_html=True,
            )
            st.write("")
            if nx.is_connected(G):
                st.success("✅ Connected graph — every vertex can reach every other vertex.")
            else:
                st.warning(f"❌ Not connected — the graph splits into {components} components.")

    with tab_matrix:
        st.markdown("Entry $A_{ij} = 1$ if there is an edge between node $i$ and node $j$, and $0$ otherwise.")
        adj_df = pd.DataFrame(nx.to_numpy_array(G, dtype=int), index=list(G.nodes()), columns=list(G.nodes()))
        st.dataframe(
            adj_df.style.map(lambda v: f"background-color: {TEAL}; color: white" if v == 1 else "color: #9aa5b1"),
            width="stretch",
        )

    with tab_degree:
        degree_df = pd.DataFrame(
            {
                "Node": list(degrees.keys()),
                "Degree deg(v)": list(degrees.values()),
                "Neighbors": [", ".join(sorted(G.neighbors(n))) or "isolated" for n in degrees],
            }
        )
        st.dataframe(degree_df, width="stretch", hide_index=True)

# ==========================================
# PAGE 3: JAVA ROUTE FINDER
# ==========================================
elif page == "🗺️ Java Route Finder":
    page_header(
        "Tool 02 / Algorithms + Geometry",
        "Java Route <em>Finder</em>",
        "Finds the shortest path between cities in Java Island using Dijkstra's Algorithm, "
        "with edge weights from the Haversine distance formula.",
    )

    CITIES = {
        "Serang": (-6.1104, 106.1640), "Jakarta": (-6.2088, 106.8456), "Bogor": (-6.5971, 106.8060),
        "Bandung": (-6.9175, 107.6191), "Cirebon": (-6.7320, 108.5523), "Purwokerto": (-7.4243, 109.2396),
        "Semarang": (-6.9667, 110.4167), "Yogyakarta": (-7.7956, 110.3695), "Surakarta": (-7.5755, 110.8243),
        "Madiun": (-7.6298, 111.5239), "Surabaya": (-7.2575, 112.7521), "Malang": (-7.9666, 112.6326),
        "Banyuwangi": (-8.2192, 114.3691),
    }
    EDGES = [
        ("Serang", "Jakarta"), ("Jakarta", "Bogor"), ("Jakarta", "Cirebon"), ("Bogor", "Bandung"),
        ("Bandung", "Cirebon"), ("Bandung", "Purwokerto"), ("Cirebon", "Purwokerto"), ("Cirebon", "Semarang"),
        ("Purwokerto", "Yogyakarta"), ("Purwokerto", "Semarang"), ("Semarang", "Yogyakarta"),
        ("Semarang", "Surakarta"), ("Semarang", "Surabaya"), ("Yogyakarta", "Surakarta"),
        ("Surakarta", "Madiun"), ("Madiun", "Surabaya"), ("Madiun", "Malang"), ("Surabaya", "Malang"),
        ("Surabaya", "Banyuwangi"), ("Malang", "Banyuwangi"),
    ]

    def haversine(coord1, coord2):
        R = 6371.0
        lat1, lon1 = math.radians(coord1[0]), math.radians(coord1[1])
        lat2, lon2 = math.radians(coord2[0]), math.radians(coord2[1])
        a = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
        return round(R * 2 * math.asin(math.sqrt(a)), 2)

    G = nx.Graph()
    for city, coords in CITIES.items():
        G.add_node(city, pos=coords)
    for u, v in EDGES:
        G.add_edge(u, v, weight=haversine(CITIES[u], CITIES[v]))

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
            folium.PolyLine([CITIES[u], CITIES[v]], color="#6aa698", weight=2, opacity=0.6, dash_array="5, 5").add_to(m)
        for u, v in zip(shortest_path, shortest_path[1:]):
            folium.PolyLine(
                [CITIES[u], CITIES[v]], color="#DC2626", weight=5, opacity=0.9,
                tooltip=f"{u} → {v}: {G[u][v]['weight']} km",
            ).add_to(m)
        for city, coords in CITIES.items():
            if city == start_city:
                color = "green"
            elif city == end_city:
                color = "red"
            elif city in shortest_path:
                color = "orange"
            else:
                color = "darkblue"
            folium.Marker(coords, popup=city, tooltip=city, icon=folium.Icon(color=color, icon="info-sign")).add_to(m)
        st_folium(m, width=None, height=500, returned_objects=[])

    with col2:
        st.markdown('<div class="kicker">Shortest path result</div>', unsafe_allow_html=True)
        st.metric("Total Distance", f"{total_distance:.2f} km")
        st.markdown("**Route Sequence:**")
        for idx, city in enumerate(shortest_path):
            if idx < len(shortest_path) - 1:
                nxt = shortest_path[idx + 1]
                st.write(f"{idx + 1}. **{city}** → {nxt} *({G[city][nxt]['weight']} km)*")
            else:
                st.write(f"{idx + 1}. **{city}** *(Destination)*")

    st.markdown(
        '<div class="formula"><b>Haversine formula</b> &nbsp; d = 2R · arcsin(√a), with '
        "a = sin²(Δφ/2) + cos φ₁ · cos φ₂ · sin²(Δλ/2) and Earth radius R = 6371 km.</div>",
        unsafe_allow_html=True,
    )
    with st.expander("All weighted edges in the network"):
        edge_df = pd.DataFrame(
            [{"From": u, "To": v, "Distance (km)": d["weight"]} for u, v, d in G.edges(data=True)]
        ).sort_values("Distance (km)")
        st.dataframe(edge_df, width="stretch", hide_index=True)

# ==========================================
# PAGE 4: GNN LAB (credit-risk simulation)
# ==========================================
elif page == "🧠 GNN Lab":
    page_header(
        "Tool 03 / Graph Neural Networks",
        "GNN <em>Lab</em>",
        "A bank wants to estimate the credit risk of Applicant A. Each node is a borrower and each edge is a "
        "financial relationship (joint loan, business partner, guarantor). A GNN combines the applicant's own "
        "features with information passed from connected borrowers.",
    )
    st.markdown(
        '<div class="notice"><b>Educational prototype.</b> Synthetic features, fixed aggregation weights, and '
        "illustrative thresholds — not a trained or validated credit scoring model.</div>",
        unsafe_allow_html=True,
    )
    st.write("")

    FEATURES = [
        ("Annual income", 65, True), ("Debt-to-income ratio", 45, False), ("Credit score", 70, True),
        ("Loan amount", 55, False), ("Default history", 10, False), ("Employment stability", 60, True),
    ]  # (label, default, higher_is_safer)
    NEIGHBORS = [
        ("B", "Joint loan", 20, True), ("C", "Business partner", 85, True), ("D", "Guarantor", 45, True),
        ("E", "Co-borrower", 15, False), ("F", "Business partner", 75, False),
    ]

    st.sidebar.header("Network Configuration")
    n_features = st.sidebar.slider("Number of input features", 1, 6, 5)
    n_hidden = st.sidebar.slider("Hidden representation size", 2, 6, 4)
    rounds = st.sidebar.radio("Message passing rounds", [1, 2], horizontal=True)

    left, right = st.columns(2)
    with left:
        st.markdown("### Stage 1 — Applicant A features")
        st.caption("Normalized values (0–100)")
        values = []
        for label, default, _ in FEATURES[:n_features]:
            values.append(st.slider(label, 0, 100, default, key=f"feat-{label}"))
    with right:
        st.markdown("### Financial relationships")
        st.caption("Connect or disconnect borrowers and adjust their risk scores")
        neighbors = []
        for nid, rel, risk, connected in NEIGHBORS:
            c1, c2 = st.columns([1, 1.6])
            on = c1.checkbox(f"{nid} — {rel}", value=connected, key=f"on-{nid}")
            score = c2.slider(f"Risk of {nid}", 0, 100, risk, key=f"risk-{nid}", disabled=not on)
            neighbors.append((nid, rel, score, on))

    # --- forward pass ---
    risk_features = [(100 - v) if FEATURES[i][2] else v for i, v in enumerate(values)]
    individual = round(sum(risk_features) / len(risk_features))
    active = [n for n in neighbors if n[3]]
    neighbor_avg = round(sum(n[2] for n in active) / len(active)) if active else individual
    combined = [round(v * 0.65 + neighbor_avg * 0.35, 1) if active else float(v) for v in risk_features]
    after = individual if not active else round(individual * 0.65 + neighbor_avg * 0.35)
    if rounds == 2 and active:
        after = round(after * 0.8 + neighbor_avg * 0.2)
    base = sum(combined) / len(combined)
    hidden = [round(max(0.0, base * (0.72 + i * 0.07)), 1) for i in range(n_hidden)]  # ReLU-style transform

    def risk_label(score):
        return "🟢 Low risk" if score < 35 else ("🟠 Medium risk" if score < 65 else "🔴 High risk")

    st.divider()
    st.markdown("### Stage 2 — Message passing & aggregation")
    g1, g2 = st.columns([1.1, 1])
    with g1:
        fig, ax = plt.subplots(figsize=(5.5, 4.2))
        fig.patch.set_facecolor(PARCHMENT)
        ax.set_facecolor(PARCHMENT)
        GN = nx.Graph()
        GN.add_node("A")
        pos = {"A": (0, 0)}
        angles = [math.radians(a) for a in (135, 45, 225, 315, 90)]
        colors, sizes = [NAVY], [1700]
        for (nid, _, score, on), ang in zip(neighbors, angles):
            GN.add_node(nid)
            pos[nid] = (math.cos(ang), math.sin(ang))
            colors.append("#16a34a" if score < 35 else (AMBER if score < 65 else "#dc2626"))
            sizes.append(1100)
            if on:
                GN.add_edge(nid, "A")
        alphas = [1.0] + [1.0 if n[3] else 0.25 for n in neighbors]
        nx.draw_networkx_edges(GN, pos, ax=ax, edge_color="#F97316", width=3, style="dashed")
        nx.draw_networkx_nodes(GN, pos, ax=ax, node_color=colors, node_size=sizes, alpha=alphas, edgecolors="white", linewidths=2)
        labels = {"A": f"A\n{after}"} | {n[0]: f"{n[0]}\n{n[2]}" for n in neighbors}
        nx.draw_networkx_labels(GN, pos, labels=labels, ax=ax, font_color="white", font_weight="bold", font_size=9)
        ax.set_axis_off()
        ax.margins(0.18)
        st.pyplot(fig)
        plt.close(fig)
        st.caption(f"{len(active)} active relationships · {len(active) * rounds} messages sent to A")
    with g2:
        st.markdown(
            "".join(f'<span class="chip">{n[0]} → A · {n[2]}</span>' for n in active)
            or "_No active relationships — Applicant A is assessed individually._",
            unsafe_allow_html=True,
        )
        agg_df = pd.DataFrame(
            {
                "Feature": [f"F{i + 1} {FEATURES[i][0]}" for i in range(n_features)],
                "Applicant (risk scale)": risk_features,
                "Neighbors": [neighbor_avg] * n_features,
                "Combined": combined,
            }
        )
        st.dataframe(agg_df, width="stretch", hide_index=True)
        st.markdown(
            "**Hidden representation h⁽¹⁾:** " + "".join(f'<span class="chip">h{i + 1} = {v}</span>' for i, v in enumerate(hidden)),
            unsafe_allow_html=True,
        )

    st.divider()
    st.markdown("### Stage 3 — Output: credit risk prediction")
    o1, o2, o3 = st.columns(3)
    o1.metric(f"Before message passing · {risk_label(individual)}", f"{individual}/100")
    o2.metric("After message passing", f"{after}/100", f"{after - individual:+d} risk points", delta_color="inverse")
    o3.metric("Predicted class", risk_label(after).split(" ", 1)[1])
    st.progress(after / 100, text=f"Network-adjusted risk: {after}/100 · {risk_label(after)}")
    st.caption("Thresholds: Low 0–34 · Medium 35–64 · High 65–100")

    with st.expander("🧪 Suggested classroom experiments"):
        st.markdown(
            """
| # | Student action | Concept demonstrated |
|---|---|---|
| 1 | Disconnect all borrowers | Individual risk assessment |
| 2 | Connect high-risk borrowers | Financial risk propagation |
| 3 | Connect low-risk borrowers | Neighbor information aggregation |
| 4 | Change the number of input features | Multidimensional node features |
| 5 | Switch between 1 and 2 rounds | Depth of message passing |
"""
        )
    st.markdown(
        '<div class="formula"><b>Key takeaway:</b> a GNN evaluates a borrower not only as an individual but '
        "also as part of a financial network.</div>",
        unsafe_allow_html=True,
    )
