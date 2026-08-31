import networkx as nx
from networkx.algorithms import community

from services.ai_model import calculate_ai_anomaly


# ============================================================
# DEGREE ANALYSIS
# ============================================================

def get_degree_analysis(G):

    degrees = sorted(
        G.degree(),
        key=lambda x: x[1],
        reverse=True
    )

    return degrees


# ============================================================
# BUILD PERSON GRAPH FROM MULTIPLE SOURCES
# ============================================================

def build_person_graph(df):

    person_graph = nx.Graph()

    # --------------------------------------------------------
    # EXISTING CRIME DATA
    # --------------------------------------------------------

    if (
        "Person" in df.columns
        and "Associated_Person" in df.columns
    ):

        person_connections = df[
            ["Person", "Associated_Person"]
        ].dropna().drop_duplicates()

        person_connections = person_connections[
            person_connections["Person"]
            != person_connections["Associated_Person"]
        ]

        for _, row in person_connections.iterrows():

            person_graph.add_edge(
                row["Person"],
                row["Associated_Person"]
            )

    return person_graph


# ============================================================
# ADD RELATIONSHIP TO GRAPH
# ============================================================

def add_relationships(
    person_graph,
    source_df,
    column1,
    column2
):

    if (
        column1 not in source_df.columns
        or column2 not in source_df.columns
    ):
        return

    connections = source_df[
        [column1, column2]
    ].dropna().drop_duplicates()

    connections = connections[
        connections[column1]
        != connections[column2]
    ]

    for _, row in connections.iterrows():

        person_graph.add_edge(
            row[column1],
            row[column2]
        )


# ============================================================
# BUILD MULTI-SOURCE PERSON GRAPH
# ============================================================

def build_multi_source_graph(data):

    person_graph = nx.Graph()

    # --------------------------------------------------------
    # FIR / POLICE RECORDS
    # --------------------------------------------------------

    if "fir_police" in data:

        fir_df = data["fir_police"]

        # Add people appearing in FIR records
        if "Person" in fir_df.columns:

            for person in fir_df["Person"].dropna().unique():

                person_graph.add_node(person)


    # --------------------------------------------------------
    # CDR RECORDS
    # --------------------------------------------------------

    if "cdr" in data:

        cdr_df = data["cdr"]

        add_relationships(
            person_graph,
            cdr_df,
            "Caller",
            "Receiver"
        )


    # --------------------------------------------------------
    # FINANCIAL TRANSACTIONS
    # --------------------------------------------------------

    if "financial" in data:

        financial_df = data["financial"]

        add_relationships(
            person_graph,
            financial_df,
            "Sender",
            "Receiver"
        )


    # --------------------------------------------------------
    # SURVEILLANCE RECORDS
    # --------------------------------------------------------

    if "surveillance" in data:

        surveillance_df = data["surveillance"]

        if "Person" in surveillance_df.columns:

            for person in surveillance_df[
                "Person"
            ].dropna().unique():

                person_graph.add_node(person)


    # --------------------------------------------------------
    # SOCIAL MEDIA INTELLIGENCE
    # --------------------------------------------------------

    if "social_media" in data:

        social_df = data["social_media"]

        if "Person" in social_df.columns:

            for person in social_df[
                "Person"
            ].dropna().unique():

                person_graph.add_node(person)


    # --------------------------------------------------------
    # CRIMINAL HISTORY
    # --------------------------------------------------------

    if "criminal_history" in data:

        history_df = data["criminal_history"]

        if "Person" in history_df.columns:

            for person in history_df[
                "Person"
            ].dropna().unique():

                person_graph.add_node(person)


    return person_graph


# ============================================================
# PERSON DEGREE ANALYSIS
# ============================================================

def get_person_degree_analysis(person_graph):

    degrees = sorted(
        person_graph.degree(),
        key=lambda x: x[1],
        reverse=True
    )

    return degrees


# ============================================================
# COMMUNITY DETECTION
# ============================================================

def detect_communities(person_graph):

    if person_graph.number_of_nodes() == 0:

        return []

    if person_graph.number_of_edges() == 0:

        return [
            set(person_graph.nodes())
        ]

    communities = community.greedy_modularity_communities(
        person_graph
    )

    return communities


# ============================================================
# PERSON NETWORK ANALYSIS
# ============================================================

def get_person_network(data, person_name):  

    # --------------------------------------------------------
    # BUILD PERSON GRAPH
    # --------------------------------------------------------

    person_graph = build_multi_source_graph(data)

    # --------------------------------------------------------
    # CHECK PERSON
    # --------------------------------------------------------

    if person_name not in person_graph:

        return None

    # --------------------------------------------------------
    # FIND DIRECT CONNECTIONS
    # --------------------------------------------------------

    connected_people = list(
        person_graph.neighbors(person_name)
    )

    # --------------------------------------------------------
    # BASIC NETWORK INDICATORS
    # --------------------------------------------------------

    degree = person_graph.degree(
        person_name
    )

    connected_count = len(
        connected_people
    )

    network_size = (
        connected_count + 1
    )

    # --------------------------------------------------------
    # RULE-BASED NETWORK SCORE
    # --------------------------------------------------------

    risk_score = min(
        100,
        (degree * 10)
        +
        (connected_count * 5)
    )

    if risk_score >= 70:

        risk_level = "HIGH"

    elif risk_score >= 40:

        risk_level = "MEDIUM"

    else:

        risk_level = "LOW"

    # --------------------------------------------------------
    # COMMUNITY DETECTION
    # --------------------------------------------------------

    detected_communities = detect_communities(
        person_graph
    )

    community_map = {}

    for community_id, group in enumerate(
        detected_communities,
        start=1
    ):

        for person in group:

            community_map[person] = (
                community_id
            )

    # --------------------------------------------------------
    # AI / ML ANALYSIS
    # --------------------------------------------------------

    ai_analysis = calculate_ai_anomaly(
    data,
    person_name
     )

    # --------------------------------------------------------
    # CREATE INVESTIGATION SUBGRAPH
    # --------------------------------------------------------

    network_nodes = [
        person_name
    ] + connected_people

    network_graph = person_graph.subgraph(
        network_nodes
    )

    # --------------------------------------------------------
    # PREPARE NODES
    # --------------------------------------------------------

    nodes = []

    for person in network_graph.nodes():

        nodes.append({

            "id":
                person,

            "degree":
                person_graph.degree(
                    person
                ),

            "community":
                community_map.get(
                    person,
                    0
                )

        })

    # --------------------------------------------------------
    # PREPARE EDGES
    # --------------------------------------------------------

    edges = []

    for person1, person2 in network_graph.edges():

        edges.append({

            "source":
                person1,

            "target":
                person2

        })

    # --------------------------------------------------------
    # RETURN RESULT
    # --------------------------------------------------------

    return {

        "person":
            person_name,

        "nodes":
            nodes,

        "edges":
            edges,

        "analysis": {

            "degree":
                degree,

            "connected_people":
                connected_count,

            "network_size":
                network_size,

            "community":
                community_map.get(
                    person_name,
                    0
                ),

            "risk_score":
                risk_score,

            "risk_level":
                risk_level,

            "ai_analysis":
                ai_analysis

        }

    }