import heapq
import math
import random

import folium
import networkx as nx
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from streamlit_folium import st_folium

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
CREAM_DARK = "#F4EFE6"
PARCHMENT = "#FDFBF7"
BORDER = "#E6DEC8"
TEAL = "#0E7C86"
TEAL_DARK = "#0F4C5C"
TEAL_LIGHT = "#E0F5F2"
ORANGE = "#F97316"
AMBER = "#D97706"

TEAL_SCALE = [[0, CREAM_DARK], [1, TEAL]]
FEATURE_SCALE = [[0, "#E0F5F2"], [0.5, TEAL], [1, NAVY]]
RISK_SCALE = [[0, "#16A34A"], [0.5, "#F59E0B"], [1, "#DC2626"]]

# ==========================================
# THEME (navy / cream / teal) + smooth motion
# ==========================================
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Instrument+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap');
html, body, .stMarkdown, p, li, label, input, textarea, button {{ font-family: 'Instrument Sans', sans-serif; }}
.stApp {{ background: {CREAM}; color: {NAVY}; }}
[data-testid="stHeader"] {{ background: rgba(250,248,245,0.85); backdrop-filter: blur(10px); border-bottom: 1px solid {BORDER}; }}
h1, h2, h3 {{ font-family: 'Playfair Display', serif !important; color: {NAVY} !important; letter-spacing: -0.02em; }}
h1 em, h2 em, h3 em {{ color: {TEAL}; }}
section[data-testid="stSidebar"] {{ background: {CREAM_DARK}; border-right: 1px solid {BORDER}; }}

@keyframes fadeUp {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
[data-testid="stMainBlockContainer"] [data-testid="stElementContainer"],
[data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"] {{ animation: fadeUp 0.45s cubic-bezier(.2,.7,.2,1) both; }}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; transition: none !important; }} }}

.kicker {{ font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; letter-spacing: 0.18em; text-transform: uppercase; color: {TEAL}; font-weight: 600; }}
.lede {{ font-size: 1.06rem; line-height: 1.7; color: rgba(15,36,68,0.72); max-width: 820px; }}
.card {{ background: {PARCHMENT}; border: 1px solid {BORDER}; border-radius: 16px; padding: 1.2rem 1.3rem; box-shadow: 0 4px 20px rgba(10,25,47,0.04); height: 100%; transition: transform .25s ease, box-shadow .25s ease; }}
.card:hover {{ transform: translateY(-3px); box-shadow: 0 12px 30px rgba(10,25,47,0.08); }}
.card h4 {{ font-family: 'Playfair Display', serif; color: {NAVY}; margin: 0.4rem 0 0.3rem 0; font-size: 1.25rem; }}
.card p {{ color: rgba(15,36,68,0.65); font-size: 0.9rem; margin: 0; }}
.team-card {{ padding: 0.9rem 0.9rem 1.2rem 0.9rem; }}
.team-photo {{ width: 100%; aspect-ratio: 1 / 1; border-radius: 12px; overflow: hidden; background: #8B8FA3; margin-bottom: 0.9rem; }}
.team-photo img {{ width: 100%; height: 100%; object-fit: cover; object-position: center 22%; transition: transform .5s cubic-bezier(.2,.7,.2,1); }}
.team-card:hover .team-photo img {{ transform: scale(1.04); }}
.team-card .kicker, .team-card h4, .team-card p {{ padding: 0 0.35rem; }}
.card-dark {{ background: {NAVY}; border-color: {NAVY}; }}
.card-dark h4, .card-dark p {{ color: #F4EFE6 !important; }}
.formula {{ border-left: 4px solid {TEAL}; background: {CREAM_DARK}; border-radius: 0 12px 12px 0; padding: 0.85rem 1.1rem; color: {NAVY}; margin: 0.4rem 0; }}
.notice {{ background: {TEAL_LIGHT}; border: 1px solid rgba(2,128,144,0.2); border-radius: 14px; padding: 0.85rem 1.1rem; color: {TEAL_DARK}; font-size: 0.92rem; }}
.banner {{ background: {NAVY}; border-radius: 22px; padding: 1.8rem 2rem; color: #F4EFE6; }}
.banner h3 {{ color: #F4EFE6 !important; }}
.banner p {{ color: rgba(244,239,230,0.7); }}
.chip {{ display: inline-block; font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; background: white; border: 1px solid {BORDER}; border-radius: 999px; padding: 0.22rem 0.7rem; margin: 0.15rem; color: {NAVY}; }}
.chip-ok {{ background: {TEAL_LIGHT}; border-color: rgba(14,124,134,0.35); color: {TEAL_DARK}; }}
.chip-no {{ background: #F8F4EC; color: rgba(15,36,68,0.5); }}
.chip-hot {{ background: #FFF1E6; border-color: rgba(249,115,22,0.4); color: #9A3412; }}

div[data-testid="stMetric"] {{ background: {PARCHMENT}; border: 1px solid {BORDER}; border-radius: 14px; padding: 0.75rem 1rem; transition: border-color .2s ease; }}
div[data-testid="stMetric"]:hover {{ border-color: rgba(14,124,134,0.45); }}
div[data-testid="stMetricValue"] {{ font-family: 'JetBrains Mono', monospace; color: {NAVY}; font-size: 1.6rem; }}
.stButton > button, .stDownloadButton > button {{ border-radius: 10px; font-weight: 600; transition: transform .15s ease, box-shadow .2s ease, background-color .2s ease; }}
.stButton > button:hover, .stDownloadButton > button:hover {{ transform: translateY(-1px); box-shadow: 0 6px 16px rgba(10,25,47,0.12); }}
.stButton > button[kind="primary"] {{ background: {TEAL}; border-color: {TEAL}; }}
.stButton > button[kind="primary"]:hover {{ background: {TEAL_DARK}; border-color: {TEAL_DARK}; }}
[data-testid="stPlotlyChart"], [data-testid="stDataFrame"] {{ border-radius: 14px; overflow: hidden; }}
button[data-baseweb="tab"] {{ transition: color .2s ease; }}
button[data-baseweb="tab"][aria-selected="true"] p {{ color: {TEAL} !important; font-weight: 600; }}

.stepper {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.6rem; margin: 0.4rem 0 0.2rem 0; }}
.step {{ display: flex; gap: 0.65rem; align-items: flex-start; padding: 0.75rem 0.85rem; border-radius: 14px; border: 1px solid {BORDER}; background: {PARCHMENT}; transition: all .3s ease; }}
.step .dot {{ flex: none; width: 1.7rem; height: 1.7rem; border-radius: 999px; display: flex; align-items: center; justify-content: center; font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; background: {CREAM_DARK}; color: rgba(15,36,68,0.55); }}
.step b {{ display: block; font-size: 0.92rem; color: rgba(15,36,68,0.6); }}
.step small {{ font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: rgba(15,36,68,0.45); }}
.step.active {{ border-color: {TEAL}; background: {TEAL_LIGHT}; box-shadow: 0 6px 18px rgba(14,124,134,0.15); }}
.step.active .dot {{ background: {TEAL}; color: white; }}
.step.active b {{ color: {NAVY}; }}
.step.done .dot {{ background: {NAVY}; color: white; }}
.step.done b {{ color: {NAVY}; }}
@media (max-width: 900px) {{ .stepper {{ grid-template-columns: repeat(2, 1fr); }} }}
</style>
""",
    unsafe_allow_html=True,
)


# ==========================================
# SHARED HELPERS
# ==========================================
def page_header(kicker: str, title: str, lede: str) -> None:
    st.markdown(f'<div class="kicker">{kicker}</div>', unsafe_allow_html=True)
    st.markdown(f"# {title}", unsafe_allow_html=True)
    st.markdown(f'<p class="lede">{lede}</p>', unsafe_allow_html=True)


def chips(items: list[tuple[str, str]]) -> None:
    """items: (text, style) where style is ok / no / hot / ''."""
    st.markdown("".join(f'<span class="chip chip-{s}">{t}</span>' for t, s in items), unsafe_allow_html=True)


def show_fig(fig: go.Figure) -> None:
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})


def base_layout(fig: go.Figure, height: int) -> go.Figure:
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=10, b=10),
        plot_bgcolor=PARCHMENT,
        paper_bgcolor=PARCHMENT,
        showlegend=False,
        font=dict(family="Instrument Sans, sans-serif", color=NAVY),
        hoverlabel=dict(bgcolor="white", font_family="Instrument Sans, sans-serif"),
        dragmode=False,
    )
    return fig


def graph_figure(
    G,
    pos,
    *,
    values=None,
    colorscale=None,
    cmin=0.0,
    cmax=1.0,
    highlight_nodes=(),
    highlight_edges=(),
    dim_nodes=(),
    arrows=(),
    node_text=None,
    hover=None,
    edge_labels=None,
    colorbar_title=None,
    height=440,
) -> go.Figure:
    hl_edges = {frozenset(e) for e in highlight_edges}
    ex, ey, hx, hy = [], [], [], []
    for u, v in G.edges():
        (x0, y0), (x1, y1) = pos[u], pos[v]
        xs, ys = (hx, hy) if frozenset((u, v)) in hl_edges else (ex, ey)
        xs.extend([x0, x1, None])
        ys.extend([y0, y1, None])
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=ex, y=ey, mode="lines", line=dict(color="rgba(27,58,107,0.35)", width=2), hoverinfo="skip"))
    if hx:
        fig.add_trace(go.Scatter(x=hx, y=hy, mode="lines", line=dict(color=ORANGE, width=4.5), hoverinfo="skip"))
    if edge_labels:
        mx = [(pos[u][0] + pos[v][0]) / 2 for (u, v) in edge_labels]
        my = [(pos[u][1] + pos[v][1]) / 2 for (u, v) in edge_labels]
        fig.add_trace(go.Scatter(
            x=mx, y=my, mode="text", text=list(edge_labels.values()),
            textfont=dict(size=10, color="rgba(15,36,68,0.6)"), hoverinfo="skip",
        ))

    nodes = list(G.nodes())
    hl = set(highlight_nodes)
    dim = set(dim_nodes)
    sizes = [46 if n in hl else 38 for n in nodes]
    opac = [0.3 if n in dim else 1.0 for n in nodes]
    text = [node_text.get(n, n) if node_text else n for n in nodes]
    if values is None:
        marker = dict(color=[ORANGE if n in hl else TEAL for n in nodes], size=sizes, opacity=opac,
                      line=dict(color="white", width=2))
        textpos, textfont = "middle center", dict(color="white", size=12, family="JetBrains Mono")
    else:
        marker = dict(
            color=[values[n] for n in nodes], colorscale=colorscale or FEATURE_SCALE, cmin=cmin, cmax=cmax,
            size=sizes, opacity=opac,
            line=dict(color=[ORANGE if n in hl else "white" for n in nodes], width=[4 if n in hl else 2 for n in nodes]),
            showscale=bool(colorbar_title),
            colorbar=dict(title=dict(text=colorbar_title or "", side="right"), thickness=12, len=0.75, outlinewidth=0),
        )
        textpos, textfont = "top center", dict(color=NAVY, size=13, family="JetBrains Mono")
    fig.add_trace(go.Scatter(
        x=[pos[n][0] for n in nodes], y=[pos[n][1] for n in nodes], mode="markers+text",
        text=text, textposition=textpos, textfont=textfont, marker=marker,
        hovertext=[hover.get(n, n) if hover else n for n in nodes], hoverinfo="text",
    ))
    for s, t in arrows:
        fig.add_annotation(
            x=pos[t][0], y=pos[t][1], ax=pos[s][0], ay=pos[s][1], xref="x", yref="y", axref="x", ayref="y",
            showarrow=True, arrowhead=3, arrowsize=1.3, arrowwidth=2.6, arrowcolor=ORANGE,
            standoff=24, startstandoff=20, text="",
        )
    xs_all = [p[0] for p in pos.values()]
    ys_all = [p[1] for p in pos.values()]
    padx = (max(xs_all) - min(xs_all)) * 0.12 + 0.25
    pady = (max(ys_all) - min(ys_all)) * 0.15 + 0.3
    base_layout(fig, height)
    fig.update_xaxes(visible=False, range=[min(xs_all) - padx, max(xs_all) + padx])
    fig.update_yaxes(visible=False, range=[min(ys_all) - pady, max(ys_all) + pady])
    return fig


def matrix_figure(M, xlabels, ylabels, colorscale, fmt="d", height=None) -> go.Figure:
    M = np.asarray(M, dtype=float)
    text = [["—" if np.isnan(v) else format(int(v) if fmt == "d" else v, fmt) for v in row] for row in M]
    fig = go.Figure(go.Heatmap(
        z=M, x=xlabels, y=ylabels, text=text, texttemplate="%{text}", colorscale=colorscale,
        showscale=False, xgap=2, ygap=2, hovertemplate="%{y} · %{x}: %{text}<extra></extra>",
    ))
    base_layout(fig, height or max(240, 34 * len(ylabels) + 70))
    fig.update_yaxes(autorange="reversed", tickfont=dict(family="JetBrains Mono"))
    fig.update_xaxes(side="top", tickfont=dict(family="JetBrains Mono"))
    return fig


# ==========================================
# PAGE 1: HOME & TEAM INTRODUCTION
# ==========================================
ASSET_BASE = "https://customer-assets-m6fa6gv7.emergentagent.net/job_actuarial-graphs--6pzut7yh/artifacts/"
TEAM = [
    ("Natania Jessica Basaria Siahaan (021202600040)", ASSET_BASE + "2b6a46183c45837a_Natania.webp"),
    ("Mitchell Mafa (021202600002)", ASSET_BASE + "7fbc0f2111aa5121_Mitchell.webp"),
    ("Kayyisah Ramadhani (021202600045)", ASSET_BASE + "3faa2a663b000136_Kayyisah.webp"),
]


def home() -> None:
    page_header(
        "Actuarial Science · Class 2 · Batch 2026",
        "Where discrete structures become <em>living systems.</em>",
        "Our Discrete Mathematics final project connects graph theory, geographic optimization, "
        "and graph neural networks to the language of actuarial risk.",
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Interactive tools", "3")
    c2.metric("Graph families", "7")
    c3.metric("Java cities", "13")
    c4.metric("GNN stages", "4")

    st.markdown("### Meet our team")
    cols = st.columns(3)
    for i, (name, photo) in enumerate(TEAM):
        cols[i].markdown(
            f'<div class="card team-card"><div class="team-photo"><img src="{photo}" alt="Photo of {name}" loading="lazy"></div>'
            f'<div class="kicker">0{i + 1}</div><h4>{name}</h4>'
            f"<p>Actuarial Science · Class 2 · Batch 2026</p></div>",
            unsafe_allow_html=True,
        )

    st.markdown("### The project in three moves")
    tools = [
        ("01 / Structure", "📊 Graph Matrix", "Build graphs from 7 families, check their properties, explore adjacency-matrix powers, and watch BFS / DFS traversals.", "", graph_page),
        ("02 / Algorithm", "🗺️ Java Route Finder", "Find the shortest route between Java cities, block cities to force detours, and replay Dijkstra's Algorithm step by step.", "card-dark", route_page),
        ("03 / Application", "🧠 GNN Simulator", "Walk through the 4 stages of a graph neural network — input graph, node features, message passing, node update.", "", gnn_page),
    ]
    cols = st.columns(3)
    for col, (kicker, title, desc, extra, target) in zip(cols, tools):
        with col:
            st.markdown(
                f'<div class="card {extra}"><div class="kicker">{kicker}</div><h4>{title}</h4><p>{desc}</p></div>',
                unsafe_allow_html=True,
            )
            st.page_link(target, label=f"Open {title.split(' ', 1)[1]} →")

    st.write("")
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
PRESETS = [
    "Random G(n, m)", "Complete Kₙ", "Cycle Cₙ", "Path Pₙ", "Star Sₙ", "Complete bipartite Kₐ,₆", "Random tree",
]


def make_graph(preset: str, n: int, m: int, seed: int, a: int, b: int):
    rng = random.Random(seed)
    if preset == "Random G(n, m)":
        G = nx.gnm_random_graph(n, m, seed=seed)
        pos = nx.spring_layout(G, seed=seed)
    elif preset == "Complete Kₙ":
        G = nx.complete_graph(n)
        pos = nx.circular_layout(G)
    elif preset == "Cycle Cₙ":
        G = nx.cycle_graph(n)
        pos = nx.circular_layout(G)
    elif preset == "Path Pₙ":
        G = nx.path_graph(n)
        pos = {i: (i, 0.25 * (i % 2)) for i in range(n)}
    elif preset == "Star Sₙ":
        G = nx.star_graph(n - 1)
        pos = nx.shell_layout(G, [[0], list(range(1, n))])
    elif preset == "Complete bipartite Kₐ,₆":
        G = nx.complete_bipartite_graph(a, b)
        pos = nx.bipartite_layout(G, list(range(a)))
    else:  # random tree: attach each new vertex to a random earlier one
        G = nx.Graph()
        G.add_nodes_from(range(n))
        for i in range(1, n):
            G.add_edge(i, rng.randrange(i))
        pos = nx.spring_layout(G, seed=seed)
    mapping = {i: f"V{i + 1}" for i in G.nodes()}
    return nx.relabel_nodes(G, mapping), {mapping[k]: (float(v[0]), float(v[1])) for k, v in pos.items()}


@st.fragment
def powers_view(A: np.ndarray, nodes: list[str]) -> None:
    k = st.slider("Power k", 1, 5, 2, key="pow_k")
    Ak = np.linalg.matrix_power(A, k)
    c1, c2 = st.columns([1.6, 1])
    with c1:
        show_fig(matrix_figure(Ak, nodes, nodes, TEAL_SCALE))
    with c2:
        st.markdown(
            f'<div class="formula"><b>Walk counting theorem</b><br>The entry (Aᵏ)ᵢⱼ counts the walks of length '
            f"<b>{k}</b> from vertex i to vertex j.</div>",
            unsafe_allow_html=True,
        )
        i = st.selectbox("From", nodes, key="pow_i")
        j = st.selectbox("To", nodes, index=min(1, len(nodes) - 1), key="pow_j")
        count = int(Ak[nodes.index(i), nodes.index(j)])
        st.metric(f"Walks of length {k} · {i} → {j}", count)
        triangles = int(round(np.trace(np.linalg.matrix_power(A, 3)) / 6))
        st.metric("Triangles = trace(A³) / 6", triangles)


@st.fragment
def traversal_view(G, pos, nodes: list[str]) -> None:
    c1, c2 = st.columns(2)
    algo = c1.segmented_control("Algorithm", ["BFS", "DFS"], default="BFS", key="trav_algo") or "BFS"
    start = c2.selectbox("Start vertex", nodes, key="trav_start")
    tree_edges = list(nx.bfs_edges(G, start)) if algo == "BFS" else list(nx.dfs_edges(G, start))
    order = [start] + [v for _, v in tree_edges]
    step = len(order)
    if len(order) > 1:
        step = st.slider("Replay the traversal", 1, len(order), len(order), key=f"trav_step_{algo}_{start}")
    visited = order[:step]
    left, right = st.columns([1.6, 1])
    with left:
        show_fig(graph_figure(
            G, pos, highlight_nodes=visited, highlight_edges=tree_edges[: step - 1],
            node_text={v: f"{v}·{i + 1}" for i, v in enumerate(visited)},
        ))
    with right:
        rule = "a queue (first in, first out) — it explores level by level." if algo == "BFS" else \
            "a stack (last in, first out) — it goes as deep as possible before backtracking."
        st.markdown(f'<div class="formula"><b>{algo}</b> uses {rule}</div>', unsafe_allow_html=True)
        st.markdown("**Visit order**")
        chips([(f"{i + 1}. {v}", "hot" if i == step - 1 else "ok") for i, v in enumerate(visited)])
        unreachable = [v for v in nodes if v not in order]
        if unreachable:
            st.warning(f"Not reachable from {start}: {', '.join(unreachable)} (different component).")
        st.caption(f"Orange edges form the {algo} spanning tree of {start}'s component.")


def graph_matrix() -> None:
    page_header(
        "Tool 01 / Graph Theory",
        "Graph Matrix <em>App</em>",
        "Build a simple undirected graph, then inspect the structure hiding inside its picture: "
        "degrees, properties, the adjacency matrix and its powers, and graph traversals.",
    )

    st.sidebar.markdown("### ⚙️ Graph settings")
    preset = st.sidebar.selectbox("Graph family", PRESETS, key="gm_preset")
    a = b = 3
    m = 0
    seed = 42
    if preset == "Complete bipartite Kₐ,₆":
        a = st.sidebar.slider("Left part size (a)", 1, 7, 3)
        b = st.sidebar.slider("Right part size (b)", 1, 7, 3)
        n = a + b
    else:
        n = st.sidebar.slider("Number of vertices (V)", 3 if preset == "Cycle Cₙ" else 2, 15, 6)
    if preset == "Random G(n, m)":
        max_e = n * (n - 1) // 2
        m = st.sidebar.slider(f"Number of edges (E) [max {max_e}]", 0, max_e, min(7, max_e))
    if preset in ("Random G(n, m)", "Random tree"):
        seed = int(st.sidebar.number_input("Random seed (change for a new graph)", min_value=1, value=42, step=1))

    G, pos = make_graph(preset, n, m, seed, a, b)
    nodes = sorted(G.nodes(), key=lambda s: int(s[1:]))
    degrees = {v: G.degree(v) for v in nodes}
    E = G.number_of_edges()
    components = nx.number_connected_components(G)
    connected = nx.is_connected(G)
    cyclomatic = E - len(nodes) + components

    m1, m2, m3, m4, m5, m6 = st.columns(6)
    m1.metric("Vertices |V|", len(nodes))
    m2.metric("Edges |E|", E)
    m3.metric("Density", f"{nx.density(G):.2f}")
    m4.metric("Components", components)
    m5.metric("Max degree Δ", max(degrees.values()))
    m6.metric("Min degree δ", min(degrees.values()))

    deg_set = set(degrees.values())
    chips([
        ("✓ Connected" if connected else "✗ Disconnected", "ok" if connected else "no"),
        ("✓ Bipartite" if nx.is_bipartite(G) else "✗ Not bipartite", "ok" if nx.is_bipartite(G) else "no"),
        ("✓ Tree" if nx.is_tree(G) else "✗ Not a tree", "ok" if nx.is_tree(G) else "no"),
        ("✓ Euler circuit" if E and nx.is_eulerian(G) else "✗ No Euler circuit", "ok" if E and nx.is_eulerian(G) else "no"),
        ("✓ Euler path" if E and nx.has_eulerian_path(G) else "✗ No Euler path", "ok" if E and nx.has_eulerian_path(G) else "no"),
        (f"{'✓' if cyclomatic else '✗'} Cycles (cyclomatic number {cyclomatic})", "ok" if cyclomatic else "no"),
        (f"✓ {deg_set.pop()}-regular" if len(deg_set) == 1 else "✗ Not regular", "ok" if len(set(degrees.values())) == 1 else "no"),
    ])

    A = nx.to_numpy_array(G, nodelist=nodes, dtype=int)
    tabs = st.tabs(["🕸️ Graph", "🔢 Adjacency matrix", "⚡ Powers Aᵏ", "📊 Degrees", "🧭 BFS / DFS"])

    with tabs[0]:
        left, right = st.columns([1.6, 1])
        with right:
            focus = st.selectbox("Highlight a vertex", ["None"] + nodes, key="gm_focus")
            if focus != "None":
                nbrs = sorted(G.neighbors(focus), key=lambda s: int(s[1:]))
                st.markdown(
                    f'<div class="formula"><b>N({focus})</b> = {{{", ".join(nbrs) or "∅"}}}<br>'
                    f"deg({focus}) = {degrees[focus]}</div>",
                    unsafe_allow_html=True,
                )
            st.markdown(
                f'<div class="formula"><b>Handshaking Lemma ✓</b><br>'
                f"Σ deg(v) = {sum(degrees.values())} = 2|E| = 2 × {E}<br>"
                f"<small>Every edge contributes exactly two endpoints.</small></div>",
                unsafe_allow_html=True,
            )
            odd = [v for v in nodes if degrees[v] % 2]
            st.caption(f"Odd-degree vertices: {', '.join(odd) or 'none'} — there is always an even number of them.")
        with left:
            if focus != "None":
                hn = [focus] + list(G.neighbors(focus))
                show_fig(graph_figure(G, pos, highlight_nodes=hn, highlight_edges=[(focus, u) for u in G.neighbors(focus)]))
            else:
                show_fig(graph_figure(G, pos))

    with tabs[1]:
        st.markdown("Entry $A_{ij} = 1$ if vertices $i$ and $j$ are adjacent, and $0$ otherwise. "
                    "For a simple undirected graph $A$ is symmetric with zeros on the diagonal, and each row sums to the degree.")
        show_fig(matrix_figure(A, nodes, nodes, TEAL_SCALE))
        st.download_button(
            "⬇️ Download matrix (CSV)", pd.DataFrame(A, index=nodes, columns=nodes).to_csv(),
            file_name="adjacency_matrix.csv", mime="text/csv",
        )

    with tabs[2]:
        powers_view(A, nodes)

    with tabs[3]:
        c1, c2 = st.columns([1, 1.2])
        with c1:
            degree_df = pd.DataFrame({
                "Vertex": nodes,
                "Degree deg(v)": [degrees[v] for v in nodes],
                "Neighbors": [", ".join(sorted(G.neighbors(v), key=lambda s: int(s[1:]))) or "isolated" for v in nodes],
            })
            st.dataframe(degree_df, width="stretch", hide_index=True)
            st.markdown(f"**Degree sequence:** ({', '.join(str(d) for d in sorted(degrees.values(), reverse=True))})")
        with c2:
            fig = go.Figure(go.Bar(x=nodes, y=[degrees[v] for v in nodes], marker_color=TEAL,
                                   hovertemplate="%{x}: degree %{y}<extra></extra>"))
            base_layout(fig, 320)
            fig.update_yaxes(title="degree", gridcolor=BORDER, dtick=1)
            show_fig(fig)

    with tabs[4]:
        traversal_view(G, pos, nodes)


# ==========================================
# PAGE 3: JAVA ROUTE FINDER
# ==========================================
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


def dijkstra_trace(H, source):
    dist = {c: math.inf for c in H.nodes}
    prev = {c: None for c in H.nodes}
    dist[source] = 0.0
    heap = [(0.0, source)]
    settled: set[str] = set()
    steps = []
    while heap:
        d, u = heapq.heappop(heap)
        if u in settled:
            continue
        settled.add(u)
        updates = []
        for v in H.neighbors(u):
            if v in settled:
                continue
            nd = round(d + H[u][v]["weight"], 2)
            if nd < dist[v]:
                updates.append((v, dist[v], nd))
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
        steps.append({"current": u, "distance": d, "dist": dict(dist), "prev": dict(prev),
                      "settled": set(settled), "updates": updates})
    return dist, prev, steps


def _swap_cities() -> None:
    st.session_state.rf_start, st.session_state.rf_end = st.session_state.rf_end, st.session_state.rf_start


@st.fragment
def dijkstra_view(steps, end_city, city_order) -> None:
    target_step = next((i for i, s in enumerate(steps) if s["current"] == end_city), len(steps) - 1)
    k = st.slider("Algorithm step", 1, len(steps), target_step + 1, key="dj_step")
    s = steps[k - 1]
    c1, c2 = st.columns([1, 1.5])
    with c1:
        dist_txt = f"{s['distance']:.2f} km"
        st.markdown(
            f'<div class="formula"><b>Step {k} of {len(steps)}</b><br>Settle <b>{s["current"]}</b> '
            f"(shortest distance {dist_txt}).</div>",
            unsafe_allow_html=True,
        )
        if s["updates"]:
            st.markdown("**Edge relaxations this step**")
            for v, old, new in s["updates"]:
                old_txt = "∞" if math.isinf(old) else f"{old:.2f}"
                st.markdown(f"- `{v}`: {old_txt} → **{new:.2f} km** (via {s['current']})")
        else:
            st.caption("No neighbor distance improved in this step.")
        if s["current"] == end_city:
            st.success(f"🎯 {end_city} is settled — its distance is now final.")
        st.caption("Dijkstra always settles the unsettled city with the smallest tentative distance "
                   "(a min-priority queue), then relaxes its edges: d(v) ← min(d(v), d(u) + w(u, v)).")
    with c2:
        updated = {v for v, _, _ in s["updates"]}
        rows = []
        for c in city_order:
            if c not in s["dist"]:
                continue
            d = s["dist"][c]
            if c == s["current"]:
                status = "📍 settling now"
            elif c in s["settled"]:
                status = "✅ settled"
            elif c in updated:
                status = "🔄 updated"
            elif not math.isinf(d):
                status = "⏳ in queue"
            else:
                status = "∞ not reached"
            rows.append({"City": c, "Tentative distance (km)": None if math.isinf(d) else d,
                         "Previous": s["prev"][c] or "—", "Status": status})
        df = pd.DataFrame(rows)

        def _row_style(row):
            if row["Status"].startswith("📍"):
                return [f"background-color: #FFF1E6; font-weight: 600"] * len(row)
            if row["Status"].startswith("🔄"):
                return [f"background-color: {TEAL_LIGHT}"] * len(row)
            return [""] * len(row)

        st.dataframe(df.style.apply(_row_style, axis=1).format({"Tentative distance (km)": lambda x: "∞" if pd.isna(x) else f"{x:.2f}"}),
                     width="stretch", hide_index=True, height=490)


def route_finder() -> None:
    page_header(
        "Tool 02 / Algorithms + Geometry",
        "Java Route <em>Finder</em>",
        "Finds the shortest path between cities in Java Island using Dijkstra's Algorithm, "
        "with edge weights from the Haversine great-circle distance formula.",
    )

    G = nx.Graph()
    for u, v in EDGES:
        G.add_edge(u, v, weight=haversine(CITIES[u], CITIES[v]))
    city_list = list(CITIES.keys())

    st.session_state.setdefault("rf_start", "Jakarta")
    st.session_state.setdefault("rf_end", "Surabaya")
    st.sidebar.markdown("### 🧭 Route selection")
    start_city = st.sidebar.selectbox("Start city", city_list, key="rf_start")
    st.sidebar.button("⇅ Swap start and destination", on_click=_swap_cities, width="stretch")
    end_city = st.sidebar.selectbox("Destination city", city_list, key="rf_end")
    avoid = st.sidebar.multiselect(
        "🚧 Avoid cities (road closures)", [c for c in city_list if c not in (start_city, end_city)],
        key=f"rf_avoid_{start_city}_{end_city}",
        help="Removes these cities from the graph, so Dijkstra must find a detour.",
    )

    H = G.copy()
    H.remove_nodes_from(avoid)
    dist, prev, steps = dijkstra_trace(H, start_city)
    reachable = not math.isinf(dist.get(end_city, math.inf))
    path = []
    if reachable:
        cur = end_city
        while cur is not None:
            path.append(cur)
            cur = prev[cur]
        path.reverse()
    total = dist.get(end_city, math.inf)
    straight = haversine(CITIES[start_city], CITIES[end_city])

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Shortest network distance", f"{total:.2f} km" if reachable else "—")
    m2.metric("Straight-line distance", f"{straight:.2f} km")
    m3.metric("Detour factor", f"{total / straight:.2f}×" if reachable and straight else "—")
    m4.metric("Intermediate stops", max(len(path) - 2, 0) if reachable else "—")

    if start_city == end_city:
        st.info("Start and destination are the same city — pick two different cities to see a route.")
    elif not reachable:
        st.error(f"No route: avoiding {', '.join(avoid)} disconnects {start_city} from {end_city}.")

    col1, col2 = st.columns([2, 1])
    with col1:
        fmap = folium.Map(location=[-7.3, 110.0], zoom_start=7)
        for u, v in G.edges():
            blocked = u in avoid or v in avoid
            folium.PolyLine(
                [CITIES[u], CITIES[v]], color="#b0b0b0" if blocked else "#6aa698", weight=2,
                opacity=0.35 if blocked else 0.7, dash_array="5, 5",
                tooltip=f"{u} – {v}: {G[u][v]['weight']} km",
            ).add_to(fmap)
        for u, v in zip(path, path[1:]):
            folium.PolyLine(
                [CITIES[u], CITIES[v]], color="#DC2626", weight=6, opacity=0.9,
                tooltip=f"{u} → {v}: {G[u][v]['weight']} km",
            ).add_to(fmap)
        for city, coords in CITIES.items():
            if city in avoid:
                color, icon = "lightgray", "remove"
            elif city == start_city:
                color, icon = "green", "play"
            elif city == end_city:
                color, icon = "red", "flag"
            elif city in path:
                color, icon = "orange", "info-sign"
            else:
                color, icon = "darkblue", "info-sign"
            folium.Marker(coords, popup=city, tooltip=city, icon=folium.Icon(color=color, icon=icon)).add_to(fmap)
        st_folium(fmap, width=None, height=500, returned_objects=[])

    with col2:
        st.markdown('<div class="kicker">Shortest path result</div>', unsafe_allow_html=True)
        if reachable and len(path) > 1:
            st.markdown(f"### {start_city} → {end_city}")
            cumulative = 0.0
            for idx, city in enumerate(path):
                if idx < len(path) - 1:
                    nxt = path[idx + 1]
                    w = G[city][nxt]["weight"]
                    cumulative += w
                    st.markdown(f"{idx + 1}. **{city}** → {nxt} · *{w} km* <small style='opacity:.55'>(Σ {cumulative:.2f})</small>",
                                unsafe_allow_html=True)
                else:
                    st.markdown(f"{idx + 1}. **{city}** 🏁 *destination*")
            if avoid:
                base_d = nx.dijkstra_path_length(G, start_city, end_city, weight="weight")
                st.markdown(f'<span class="chip chip-hot">+{total - base_d:.2f} km because of closures</span>',
                            unsafe_allow_html=True)
        else:
            st.caption("No route to display.")

    tabs = st.tabs(["🧠 Dijkstra step by step", "📏 Haversine worked example", "🗂️ Distance matrix", "🧾 All edges"])
    with tabs[0]:
        dijkstra_view(steps, end_city, city_list)
    with tabs[1]:
        if reachable and len(path) > 1:
            u, v = path[0], path[1]
        else:
            u, v = EDGES[0]
        (la1, lo1), (la2, lo2) = CITIES[u], CITIES[v]
        p1, p2 = math.radians(la1), math.radians(la2)
        dp, dl = p2 - p1, math.radians(lo2 - lo1)
        a_val = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
        c_val = 2 * math.asin(math.sqrt(a_val))
        st.markdown(f"Edge weight for the first route segment **{u} → {v}**:")
        st.latex(r"a = \sin^2\!\left(\tfrac{\Delta\varphi}{2}\right) + \cos\varphi_1\cos\varphi_2\sin^2\!\left(\tfrac{\Delta\lambda}{2}\right),\qquad d = 2R\arcsin\sqrt{a}")
        st.latex(rf"\varphi_1 = {p1:.4f},\ \varphi_2 = {p2:.4f},\ \Delta\varphi = {dp:.4f},\ \Delta\lambda = {dl:.4f}\ \text{{(radians)}}")
        st.latex(rf"a = {a_val:.6f},\qquad d = 2 \times 6371 \times \arcsin\sqrt{{{a_val:.6f}}} = {6371 * c_val:.2f}\ \text{{km}}")
    with tabs[2]:
        order = [c for c in city_list if c in H.nodes]
        apsp = dict(nx.all_pairs_dijkstra_path_length(H, weight="weight"))
        D = np.array([[apsp[i].get(j, np.nan) for j in order] for i in order])
        short = [c[:4] for c in order]
        show_fig(matrix_figure(D, short, order, TEAL_SCALE, fmt=".0f", height=520))
        st.caption("All-pairs shortest-path distances (km) over the current network. Columns use 4-letter city abbreviations.")
    with tabs[3]:
        edge_df = pd.DataFrame(
            [{"From": u, "To": v, "Distance (km)": d["weight"], "Open": "✅" if (u not in avoid and v not in avoid) else "🚧"}
             for u, v, d in G.edges(data=True)]
        ).sort_values("Distance (km)")
        st.dataframe(edge_df, width="stretch", hide_index=True)


# ==========================================
# PAGE 4: GNN LAB
# ==========================================
CREDIT_NODES = ["A", "B", "C", "D", "E", "F"]
CREDIT_NAMES = {"A": "Applicant A", "B": "Borrower B", "C": "Borrower C", "D": "Borrower D",
                "E": "Borrower E", "F": "Borrower F"}
CREDIT_EDGES = [
    ("A", "B", "joint loan"), ("A", "C", "business partner"), ("A", "D", "guarantor"),
    ("B", "E", "co-borrower"), ("C", "F", "business partner"), ("D", "E", "guarantor"), ("C", "D", "shared employer"),
]
CREDIT_POS = {"A": (0.0, 0.0), "B": (-1.3, 0.9), "C": (1.3, 0.9), "D": (0.0, -1.2), "E": (-1.6, -1.0), "F": (2.5, 1.6)}
CREDIT_FEATURES = ["Debt-to-income", "Missed payments", "Credit utilization", "Income volatility"]
CREDIT_X = {
    "A": [0.35, 0.10, 0.40, 0.30], "B": [0.20, 0.05, 0.25, 0.15], "C": [0.85, 0.70, 0.90, 0.75],
    "D": [0.40, 0.30, 0.45, 0.35], "E": [0.15, 0.05, 0.20, 0.10], "F": [0.75, 0.60, 0.80, 0.70],
}
STAGES = [
    ("Input Graph", "G = (V, E)"),
    ("Node Features", "X = n × d feature matrix"),
    ("Message Passing", "m_v = AGG{h_u : u ∈ N(v)}"),
    ("Node Update", "h_v' = σ(α·h_v + β·m_v + b)"),
]
CREDIT_SOURCE = "💳 Credit-risk network"
CUSTOM_SOURCE = "✏️ Draw your own graph"


def risk_score(vec) -> float:
    return float(np.clip(np.mean(vec), 0, 1) * 100)


def risk_label(score: float) -> str:
    return "🟢 Low" if score < 35 else ("🟠 Medium" if score < 65 else "🔴 High")


def default_custom_edges(n: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    order = list(range(1, n + 1))
    rng.shuffle(order)
    pairs = {tuple(sorted((order[i], order[i + 1]))) for i in range(n - 1)}
    candidates = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1) if (i, j) not in pairs]
    rng.shuffle(candidates)
    pairs |= set(candidates[:2])
    return [f"V{i}–V{j}" for i, j in sorted(pairs)]


def gnn_forward(nodes, adj, X, agg, alpha, beta, bias, act, layers):
    f = {"ReLU": lambda z: np.maximum(0.0, z), "Sigmoid": lambda z: 1 / (1 + np.exp(-z)), "Tanh": np.tanh}[act]
    idx = {v: i for i, v in enumerate(nodes)}
    H = np.asarray(X, dtype=float)
    out = []
    for _ in range(layers):
        M = np.zeros_like(H)
        for v in nodes:
            if adj[v]:
                stack = H[[idx[u] for u in adj[v]]]
                M[idx[v]] = stack.mean(0) if agg == "Mean" else (stack.sum(0) if agg == "Sum" else stack.max(0))
        Z = alpha * H + beta * M + bias
        Hn = f(Z)
        out.append({"H": H, "M": M, "Z": Z, "H_next": Hn})
        H = Hn
    return out


def _set_stage(s: int) -> None:
    st.session_state.gnn_stage = s


def _apply_feature_edits(sig, key) -> None:
    df = st.session_state.gnn_X[sig]
    for r, changes in st.session_state[key]["edited_rows"].items():
        for col, val in changes.items():
            if val is not None:
                df.iloc[int(r), df.columns.get_loc(col)] = float(val)


def _reset_features(sig, default_df, randomize: bool) -> None:
    if randomize:
        rng = np.random.default_rng()
        st.session_state.gnn_X[sig] = pd.DataFrame(
            np.round(rng.uniform(0, 1, default_df.shape), 2), index=default_df.index, columns=default_df.columns)
    else:
        st.session_state.gnn_X[sig] = default_df.copy()
    st.session_state.gnn_ver[sig] = st.session_state.gnn_ver.get(sig, 0) + 1


def stepper_bar(stage: int) -> None:
    html = '<div class="stepper">'
    for i, (title, sub) in enumerate(STAGES, start=1):
        cls = "active" if i == stage else ("done" if i < stage else "")
        mark = "✓" if i < stage else str(i)
        html += f'<div class="step {cls}"><span class="dot">{mark}</span><div><b>{title}</b><small>{sub}</small></div></div>'
    st.markdown(html + "</div>", unsafe_allow_html=True)
    st.progress(stage / 4)


def nav_buttons(stage: int, where: str) -> None:
    c1, _, c3 = st.columns([1, 3, 1])
    c1.button("← Back", key=f"gnn_back_{where}", disabled=stage == 1, on_click=_set_stage, args=(stage - 1,), width="stretch")
    if stage < 4:
        c3.button(f"Next: {STAGES[stage][0]} →", key=f"gnn_next_{where}", type="primary",
                  on_click=_set_stage, args=(stage + 1,), width="stretch")
    else:
        c3.button("↺ Start over", key=f"gnn_restart_{where}", type="primary", on_click=_set_stage, args=(1,), width="stretch")


def layer_picker(layers: int, key: str) -> int:
    if layers == 1:
        return 0
    labels = [f"Layer {i}" for i in range(1, layers + 1)]
    choice = st.segmented_control("Layer", labels, default=labels[0], key=key) or labels[0]
    return labels.index(choice)


@st.fragment
def gnn_stepper(cfg: dict) -> None:
    nodes, adj, pos = cfg["nodes"], cfg["adj"], cfg["pos"]
    is_credit, sig, feats = cfg["is_credit"], cfg["sig"], cfg["features"]
    G = nx.Graph()
    G.add_nodes_from(nodes)
    G.add_edges_from((u, v) for u, v, _ in cfg["edges"])
    X_df = st.session_state.gnn_X[sig]
    X = X_df.to_numpy(dtype=float)
    out = gnn_forward(nodes, adj, X, cfg["agg"], cfg["alpha"], cfg["beta"], cfg["bias"], cfg["act"], cfg["layers"])
    names = CREDIT_NAMES if is_credit else {v: v for v in nodes}
    edge_labels = {(u, v): lbl for u, v, lbl in cfg["edges"]} if is_credit else None
    value_scale = RISK_SCALE if is_credit else FEATURE_SCALE
    scale_title = "risk" if is_credit else "mean h"

    stage = st.session_state.setdefault("gnn_stage", 1)
    stepper_bar(stage)
    nav_buttons(stage, "top")
    st.write("")

    # ---------- Stage 1: input graph ----------
    if stage == 1:
        st.markdown("### Stage 1 · <em>Input Graph</em>", unsafe_allow_html=True)
        st.markdown(
            "A GNN works on a graph **G = (V, E)**. "
            + ("Each **node is a borrower** and each **edge is a financial relationship** (joint loan, guarantor, business partner…). "
               if is_credit else "Each node is an entity and each edge says *these two nodes are connected*. ")
            + "The structure decides **who can send information to whom**."
        )
        left, right = st.columns([1.5, 1])
        with left:
            show_fig(graph_figure(G, pos, edge_labels=edge_labels, hover={v: names[v] for v in nodes}))
        with right:
            c1, c2 = st.columns(2)
            c1.metric("Nodes |V|", len(nodes))
            c2.metric("Edges |E|", G.number_of_edges())
            st.dataframe(pd.DataFrame({
                "Node": nodes,
                "Name": [names[v] for v in nodes],
                "Neighbors N(v)": [", ".join(adj[v]) or "—" for v in nodes],
                "Degree": [len(adj[v]) for v in nodes],
            }), width="stretch", hide_index=True)
            isolated = [v for v in nodes if not adj[v]]
            if isolated:
                st.warning(f"{', '.join(isolated)} has no neighbors — it will receive no messages.")

    # ---------- Stage 2: node features ----------
    elif stage == 2:
        st.markdown("### Stage 2 · <em>Node Features</em>", unsafe_allow_html=True)
        st.markdown(
            f"Every node v gets a feature vector **h_v⁽⁰⁾ = x_v** with **d = {len(feats)}** numbers. "
            "Stacked together they form the feature matrix **X** (one row per node). "
            + ("Values are scaled 0–1 where **higher means riskier**. " if is_credit else "")
            + "✏️ **Click any cell to edit it.**"
        )
        ver = st.session_state.gnn_ver.get(sig, 0)
        key = f"gnn_editor_{abs(hash(sig))}_{ver}"
        left, right = st.columns([1.1, 1])
        with left:
            show_df = X_df.copy()
            show_df.index = [f"{v} · {names[v]}" if is_credit else v for v in nodes]
            st.data_editor(
                show_df, key=key, on_change=_apply_feature_edits, args=(sig, key), width="stretch",
                column_config={c: st.column_config.NumberColumn(c, min_value=0.0, max_value=1.0, step=0.05, format="%.2f")
                               for c in feats},
            )
            b1, b2 = st.columns(2)
            b1.button("🎲 Randomize features", on_click=_reset_features, args=(sig, cfg["default_X"], True), width="stretch")
            b2.button("↺ Reset to defaults", on_click=_reset_features, args=(sig, cfg["default_X"], False), width="stretch")
            if is_credit:
                st.dataframe(pd.DataFrame({
                    "Borrower": [names[v] for v in nodes],
                    "Own risk score": [f"{risk_score(X[i]):.0f}/100" for i in range(len(nodes))],
                    "Class": [risk_label(risk_score(X[i])) for i in range(len(nodes))],
                }), width="stretch", hide_index=True)
        with right:
            show_fig(matrix_figure(X, feats, nodes, FEATURE_SCALE, fmt=".2f", height=max(240, 40 * len(nodes) + 70)))
            vals = {v: (risk_score(X[i]) / 100 if is_credit else float(X[i].mean())) for i, v in enumerate(nodes)}
            show_fig(graph_figure(G, pos, values=vals, colorscale=value_scale, colorbar_title=scale_title,
                                  hover={v: f"{names[v]} · mean feature {X[i].mean():.2f}" for i, v in enumerate(nodes)},
                                  height=330))

    # ---------- Stage 3: message passing ----------
    elif stage == 3:
        st.markdown("### Stage 3 · <em>Message Passing</em>", unsafe_allow_html=True)
        st.markdown(
            f"Every node **receives the feature vectors of its neighbors** and combines them with an aggregation "
            f"function (**{cfg['agg']}**). This happens for **all nodes at the same time**. Pick a node to zoom in."
        )
        li = layer_picker(cfg["layers"], "gnn_layer3")
        focus = st.segmented_control("Focus node", nodes, default=nodes[0], key="gnn_focus3") or nodes[0]
        res = out[li]
        H, M = res["H"], res["M"]
        idx = {v: i for i, v in enumerate(nodes)}
        nb = adj[focus]
        left, right = st.columns([1.3, 1])
        with left:
            vals = {v: (risk_score(H[idx[v]]) / 100 if is_credit else float(H[idx[v]].mean())) for v in nodes}
            show_fig(graph_figure(
                G, pos, values=vals, colorscale=value_scale, colorbar_title=scale_title,
                highlight_nodes=[focus] + nb, highlight_edges=[(focus, u) for u in nb],
                dim_nodes=[v for v in nodes if v != focus and v not in nb], arrows=[(u, focus) for u in nb],
                hover={v: names[v] for v in nodes},
            ))
        with right:
            st.markdown(f"**Messages received by {names[focus]}** (layer {li + 1})")
            if nb:
                rel = {frozenset((a, b)): lbl for a, b, lbl in cfg["edges"]}
                rows = [{"From": f"{u} · {rel[frozenset((u, focus))]}" if is_credit else u,
                         **{f: round(float(H[idx[u]][k]), 3) for k, f in enumerate(feats)}} for u in nb]
                rows.append({"From": f"→ m_{focus} ({cfg['agg'].lower()})", **{f: round(float(M[idx[focus]][k]), 3) for k, f in enumerate(feats)}})
                msg_df = pd.DataFrame(rows)
                st.dataframe(
                    msg_df.style.apply(lambda r: [f"background-color: {TEAL_LIGHT}; font-weight: 600"] * len(r)
                                       if str(r["From"]).startswith("→") else [""] * len(r), axis=1).format(precision=3),
                    width="stretch", hide_index=True,
                )
                agg_tex = {"Mean": r"\operatorname{mean}", "Sum": r"\sum", "Max": r"\max"}[cfg["agg"]]
                st.latex(rf"m_{{{focus}}}^{{({li + 1})}} = {agg_tex}\{{\, " + ", ".join(f"h_{{{u}}}" for u in nb) + r" \,\}")
            else:
                st.info(f"{focus} has no neighbors, so it receives no messages: m = 0.")
        st.markdown("**All nodes at once — aggregated message matrix M**")
        show_fig(matrix_figure(M, feats, nodes, FEATURE_SCALE, fmt=".2f", height=max(220, 36 * len(nodes) + 70)))
        with st.expander("🔢 Matrix view (link to the adjacency matrix)"):
            A = nx.to_numpy_array(G, nodelist=nodes, dtype=int)
            if cfg["agg"] == "Mean":
                st.latex(r"M = D^{-1} A H \quad\text{where } D = \operatorname{diag}(\deg v)")
            elif cfg["agg"] == "Sum":
                st.latex(r"M = A H")
            else:
                st.markdown("Max aggregation takes the element-wise maximum, so it has no single matrix-product form.")
            show_fig(matrix_figure(A, nodes, nodes, TEAL_SCALE, height=max(220, 34 * len(nodes) + 70)))
            st.caption("Row v of A selects the neighbors of v — that is exactly who sends messages to v.")

    # ---------- Stage 4: node update ----------
    else:
        st.markdown("### Stage 4 · <em>Node Update</em>", unsafe_allow_html=True)
        st.markdown("Each node combines **its own vector** with the **aggregated message** and passes the result "
                    "through an activation function. This gives the **new node representation**.")
        st.latex(r"h_v^{(l+1)} = \sigma\!\left(\alpha\, h_v^{(l)} + \beta\, m_v^{(l)} + b\right)")
        chips([(f"α = {cfg['alpha']:.2f}", "ok"), (f"β = {cfg['beta']:.2f}", "ok"), (f"b = {cfg['bias']:.2f}", "ok"),
               (f"σ = {cfg['act']}", "ok"), (f"AGG = {cfg['agg']}", "ok"), (f"{cfg['layers']} layer(s)", "ok")])
        li = layer_picker(cfg["layers"], "gnn_layer4")
        focus = st.segmented_control("Focus node", nodes, default=nodes[0], key="gnn_focus4") or nodes[0]
        res = out[li]
        idx = {v: i for i, v in enumerate(nodes)}
        i = idx[focus]
        breakdown = pd.DataFrame({
            "Feature": feats,
            f"h_{focus} (before)": res["H"][i],
            f"m_{focus} (message)": res["M"][i],
            "z = αh + βm + b": res["Z"][i],
            f"σ(z) = h_{focus}' (after)": res["H_next"][i],
        })
        c1, c2 = st.columns([1.1, 1])
        with c1:
            st.markdown(f"**Update for {names[focus]} · layer {li + 1}**")
            st.dataframe(breakdown.style.format(precision=3), width="stretch", hide_index=True)
        with c2:
            fig = go.Figure()
            fig.add_bar(name="before", x=feats, y=res["H"][i], marker_color="#B9C9C5")
            fig.add_bar(name="after", x=feats, y=res["H_next"][i], marker_color=TEAL)
            base_layout(fig, 260)
            fig.update_layout(barmode="group", showlegend=True, legend=dict(orientation="h", y=1.15))
            fig.update_yaxes(gridcolor=BORDER)
            show_fig(fig)

        H0, HL = out[0]["H"], out[-1]["H_next"]
        g1, g2 = st.columns(2)
        before_vals = {v: (risk_score(H0[idx[v]]) / 100 if is_credit else float(H0[idx[v]].mean())) for v in nodes}
        after_vals = {v: (risk_score(HL[idx[v]]) / 100 if is_credit else float(HL[idx[v]].mean())) for v in nodes}
        cmax = 1.0 if is_credit else max(1.0, max(after_vals.values()), max(before_vals.values()))
        with g1:
            st.markdown("**Before the GNN (input features)**")
            show_fig(graph_figure(G, pos, values=before_vals, colorscale=value_scale, cmax=cmax,
                                  hover={v: f"{names[v]} · {before_vals[v]:.2f}" for v in nodes}, height=340))
        with g2:
            st.markdown(f"**After {cfg['layers']} layer(s) of message passing**")
            show_fig(graph_figure(G, pos, values=after_vals, colorscale=value_scale, cmax=cmax, colorbar_title=scale_title,
                                  hover={v: f"{names[v]} · {after_vals[v]:.2f}" for v in nodes}, height=340))

        if is_credit:
            rows = []
            for v in nodes:
                rb, ra = risk_score(H0[idx[v]]), risk_score(HL[idx[v]])
                rows.append({"Borrower": names[v], "Risk before": round(rb), "Class before": risk_label(rb),
                             "Risk after": round(ra), "Class after": risk_label(ra), "Change": f"{round(ra) - round(rb):+d}"})
            res_df = pd.DataFrame(rows)
            st.markdown("**Credit-risk prediction for every borrower**")
            st.dataframe(res_df, width="stretch", hide_index=True)
            changed = [r["Borrower"] for r in rows if r["Class before"] != r["Class after"]]
            if changed:
                st.success(f"Message passing changed the risk class of: {', '.join(changed)}. "
                           "Risk from their neighbors propagated through the network — e.g. Applicant A is pulled up by risky business partner C.")
            else:
                st.info("No borrower changed class — try a stronger neighbor weight β, Sum aggregation, or more layers.")
        else:
            st.markdown("**New representation of every node (final layer)**")
            show_fig(matrix_figure(HL, feats, nodes, FEATURE_SCALE, fmt=".2f", height=max(220, 36 * len(nodes) + 70)))

        if cfg["layers"] > 1:
            fig = go.Figure()
            for v in nodes:
                series = [before_vals[v]] + [
                    (risk_score(o["H_next"][idx[v]]) / 100 if is_credit else float(o["H_next"][idx[v]].mean())) for o in out]
                fig.add_scatter(x=list(range(cfg["layers"] + 1)), y=series, mode="lines+markers", name=v)
            base_layout(fig, 300)
            fig.update_layout(showlegend=True, legend=dict(orientation="h", y=1.15))
            fig.update_xaxes(title="layer", dtick=1, gridcolor=BORDER)
            fig.update_yaxes(title=scale_title, gridcolor=BORDER)
            st.markdown("**How each node evolves across layers** — each extra layer mixes in information from neighbors one hop further away.")
            show_fig(fig)

        readout = HL.mean(axis=0)
        st.markdown(
            f'<div class="formula"><b>Graph readout</b> (mean of all node vectors): '
            f'[{", ".join(f"{x:.2f}" for x in readout)}]<br>'
            "<b>Key takeaway:</b> after message passing, a node is described not only by its own features "
            "but also by its neighborhood in the graph.</div>",
            unsafe_allow_html=True,
        )

    st.write("")
    nav_buttons(stage, "bottom")


def gnn_lab() -> None:
    page_header(
        "Tool 03 / Graph Neural Networks",
        "GNN <em>Simulator</em>",
        "A step-by-step simulation of one graph neural network: build the input graph, assign node features, "
        "pass messages between neighbors, and update every node's representation.",
    )

    sb = st.sidebar
    sb.markdown("### ⚙️ Lab setup")
    if True:
        source = sb.segmented_control("Graph", [CREDIT_SOURCE, CUSTOM_SOURCE], default=CREDIT_SOURCE, key="gnn_source") or CREDIT_SOURCE
        d = sb.slider("Features per node (d)", 1, 4, 4 if source == CREDIT_SOURCE else 3, key=f"gnn_d_{source}")
        agg = sb.segmented_control("Aggregation", ["Mean", "Sum", "Max"], default="Mean", key="gnn_agg") or "Mean"
        layers = sb.slider("GNN layers", 1, 3, 1, key="gnn_layers")
        sb.markdown("**Update function** h' = σ(α·h + β·m + b)")
        alpha = sb.slider("Self weight α", 0.0, 1.5, 0.6, 0.05, key="gnn_alpha")
        beta = sb.slider("Neighbor weight β", 0.0, 1.5, 0.4, 0.05, key="gnn_beta")
        bias = sb.slider("Bias b", -0.5, 0.5, 0.0, 0.05, key="gnn_bias")
        act = sb.selectbox("Activation σ", ["ReLU", "Sigmoid", "Tanh"], key="gnn_act")

        if source == CREDIT_SOURCE:
            nodes = CREDIT_NODES
            edges = CREDIT_EDGES
            pos = CREDIT_POS
            feats = CREDIT_FEATURES[:d]
            default_X = pd.DataFrame([CREDIT_X[v][:d] for v in nodes], index=nodes, columns=feats)
            sig = ("credit", d)
            st.markdown('<div class="notice"><b>Educational prototype.</b> Synthetic borrowers, fixed weights and '
                        "illustrative thresholds — not a trained or validated credit scoring model.</div>",
                        unsafe_allow_html=True)
        else:
            sb.markdown("**Your graph**")
            n = sb.slider("Nodes", 3, 8, 6, key="gnn_n")
            seed = int(sb.number_input("Seed", 1, 9999, 7, key="gnn_seed"))
            nodes = [f"V{i}" for i in range(1, n + 1)]
            all_pairs = [f"V{i}–V{j}" for i in range(1, n + 1) for j in range(i + 1, n + 1)]
            chosen = sb.multiselect("Edges — add or remove connections", all_pairs,
                                     default=default_custom_edges(n, seed), key=f"gnn_edges_{n}_{seed}")
            edges = [(p.split("–")[0], p.split("–")[1], "") for p in chosen]
            pos = {v: (math.cos(math.pi / 2 - 2 * math.pi * i / n), math.sin(math.pi / 2 - 2 * math.pi * i / n))
                   for i, v in enumerate(nodes)}
            feats = [f"x{k}" for k in range(1, d + 1)]
            rng = np.random.default_rng(seed)
            default_X = pd.DataFrame(np.round(rng.uniform(0, 1, (n, d)), 2), index=nodes, columns=feats)
            sig = ("custom", n, seed, d)

    adj = {v: [] for v in nodes}
    for u, v, _ in edges:
        adj[u].append(v)
        adj[v].append(u)
    st.session_state.setdefault("gnn_X", {})
    st.session_state.setdefault("gnn_ver", {})
    if sig not in st.session_state.gnn_X:
        st.session_state.gnn_X[sig] = default_X.copy()

    gnn_stepper({
        "nodes": nodes, "edges": edges, "adj": adj, "pos": pos, "features": feats, "sig": sig,
        "default_X": default_X, "is_credit": source == CREDIT_SOURCE, "agg": agg, "alpha": alpha,
        "beta": beta, "bias": bias, "act": act, "layers": layers,
    })


# ==========================================
# NAVIGATION
# ==========================================
home_page = st.Page(home, title="Home", icon="🏠", default=True)
graph_page = st.Page(graph_matrix, title="Graph Matrix", icon="📊", url_path="graph-matrix")
route_page = st.Page(route_finder, title="Java Route Finder", icon="🗺️", url_path="java-route-finder")
gnn_page = st.Page(gnn_lab, title="GNN Simulator", icon="🧠", url_path="gnn-simulator")

st.navigation([home_page, graph_page, route_page, gnn_page], position="top").run()
