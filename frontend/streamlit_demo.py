
import streamlit as st
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Streamlit Demo",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Investigation Dashboard")
st.caption("A small Streamlit demo — no JavaScript required.")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Search", "Network Analysis"]
)

# Demo data
data = pd.DataFrame({
    "Case": ["C-101", "C-102", "C-103", "C-104", "C-105"],
    "Person": ["Person_41", "Person_36", "Person_43", "Person_41", "Person_29"],
    "Phone": ["Phone_4", "Phone_19", "Phone_4", "Phone_20", "Phone_19"],
    "Location": ["Delhi", "Noida", "Delhi", "Agra", "Delhi"],
    "Crime": ["Fraud", "Theft", "Cybercrime", "Robbery", "Fraud"]
})

if page == "Dashboard":
    st.header("Dashboard")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Cases", len(data))
    c2.metric("People", data["Person"].nunique())
    c3.metric("Phones", data["Phone"].nunique())
    c4.metric("Locations", data["Location"].nunique())

    st.subheader("Recent Cases")
    st.dataframe(data, use_container_width=True, hide_index=True)

    st.subheader("Crime Types")
    st.bar_chart(data["Crime"].value_counts())

elif page == "Search":
    st.header("Search")

    query = st.text_input(
        "Search for a person, case, phone, or location",
        placeholder="Try Person_41 or Phone_4"
    )

    if query:
        mask = data.astype(str).apply(
            lambda column: column.str.contains(query, case=False, na=False)
        ).any(axis=1)

        results = data[mask]

        if len(results):
            st.success(f"{len(results)} matching record(s) found.")
            st.dataframe(results, use_container_width=True, hide_index=True)
        else:
            st.warning("No matching records found.")

else:
    st.header("Network Analysis")

    G = nx.Graph()

    for _, row in data.iterrows():
        G.add_edge(row["Person"], row["Phone"])
        G.add_edge(row["Person"], row["Case"])
        G.add_edge(row["Case"], row["Location"])

    st.write(
        f"**Nodes:** {G.number_of_nodes()}  |  "
        f"**Connections:** {G.number_of_edges()}"
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(
        G,
        pos,
        ax=ax,
        with_labels=True,
        node_size=1800,
        font_size=8
    )
    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Most Connected Entities")
    degrees = sorted(G.degree(), key=lambda x: x[1], reverse=True)
    degree_df = pd.DataFrame(degrees[:10], columns=["Entity", "Connections"])
    st.dataframe(degree_df, use_container_width=True, hide_index=True)

st.divider()
st.caption("Streamlit demo • Python-powered interactive web UI")
