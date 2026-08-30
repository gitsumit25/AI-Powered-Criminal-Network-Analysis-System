import networkx as nx


def build_main_graph(df):

    G = nx.Graph()

    # Person <-> Phone
    for _, row in df[["Person", "Phone"]].drop_duplicates().iterrows():
        G.add_edge(row["Person"], row["Phone"])

    # Person <-> Vehicle
    for _, row in df[["Person", "Vehicle"]].drop_duplicates().iterrows():
        G.add_edge(row["Person"], row["Vehicle"])

    # Person <-> Case
    for _, row in df[["Person", "Case_ID"]].drop_duplicates().iterrows():
        G.add_edge(row["Person"], row["Case_ID"])

    # Case <-> Location
    for _, row in df[["Case_ID", "Location"]].drop_duplicates().iterrows():
        G.add_edge(row["Case_ID"], row["Location"])

    # Person <-> Associated Person
    for _, row in df[
        ["Person", "Associated_Person"]
    ].drop_duplicates().iterrows():

        if row["Person"] != row["Associated_Person"]:
            G.add_edge(
                row["Person"],
                row["Associated_Person"]
            )

    return G