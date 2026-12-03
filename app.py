import streamlit as st

st.set_page_config(
    page_title="Discrete Math Project - Actuarial Science Class 2",
    page_icon="🕸️",
    layout="wide"
)

# Header
st.title("🕸️ Discrete Mathematics Final Project")
st.markdown("### Actuarial Science — Class 2 (Batch 2026)")
st.divider()

# Team Members Section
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

# Project Overview
st.subheader("📌 Project Overview")
st.markdown("""
Welcome to our Discrete Mathematics final exam project! Use the **sidebar** on the left to explore the two applications:

1. **📊 Graph Matrix App**  
   Generate simple undirected graphs by choosing the number of vertices ($V$) and edges ($E$), inspect node degrees, verify the **Handshaking Lemma** ($\\sum \\deg(v) = 2|E|$), and view the **Adjacency Matrix**.

2. **🗺️ Java Route Finder**  
   Explore a city network across Java Island and calculate the shortest route between two cities using **Dijkstra's Algorithm** and the **Haversine distance formula**.
""")