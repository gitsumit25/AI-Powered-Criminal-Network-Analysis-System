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
# BUILD PERSON GRAPH
# ============================================================

def build_person_graph(df):

    person_connections = df[
        ["Person", "Associated_Person"]
    ].drop_duplicates()

    # Remove self-connections
    person_connections = person_connections[
        person_connections["Person"]
        != person_connections["Associated_Person"]
    ]

    person_graph = nx.Graph()

    for _, row in person_connections.iterrows():

        person_graph.add_edge(
            row["Person"],
            row["Associated_Person"]
        )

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

    communities = community.greedy_modularity_communities(
        person_graph
    )

    return communities


# ============================================================
# PERSON NETWORK ANALYSIS
# ============================================================

def get_person_network(df, person_name):

    # --------------------------------------------------------
    # BUILD COMPLETE PERSON NETWORK
    # --------------------------------------------------------

    person_graph = build_person_graph(df)


    # --------------------------------------------------------
    # CHECK WHETHER PERSON EXISTS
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


    # Map each person to a community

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
        df,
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
    # RETURN COMPLETE RESULT
    # --------------------------------------------------------

    return {

        "person":
            person_name,

        "nodes":
            nodes,

        "edges":
            edges,

        "analysis": {

            # Network statistics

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

            # Rule-based network score

            "risk_score":
                risk_score,

            "risk_level":
                risk_level,

            # AI / ML result

            "ai_analysis":
                ai_analysis

        }

    }