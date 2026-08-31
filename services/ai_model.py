import pandas as pd
import networkx as nx
from sklearn.ensemble import IsolationForest


def calculate_ai_anomaly(data, person_name):
    """
    Calculate an AI-based network anomaly score
    using relationships collected from multiple sources.
    """

    # ========================================================
    # BUILD UNIFIED PERSON GRAPH
    # ========================================================

    G = nx.Graph()

    # --------------------------------------------------------
    # CDR relationships
    # --------------------------------------------------------

    if "cdr" in data:

        cdr_df = data["cdr"]

        if (
            "Caller" in cdr_df.columns
            and "Receiver" in cdr_df.columns
        ):

            for _, row in cdr_df.dropna(
                subset=["Caller", "Receiver"]
            ).iterrows():

                if row["Caller"] != row["Receiver"]:

                    G.add_edge(
                        row["Caller"],
                        row["Receiver"]
                    )

    # --------------------------------------------------------
    # Financial relationships
    # --------------------------------------------------------

    if "financial" in data:

        financial_df = data["financial"]

        if (
            "Sender" in financial_df.columns
            and "Receiver" in financial_df.columns
        ):

            for _, row in financial_df.dropna(
                subset=["Sender", "Receiver"]
            ).iterrows():

                if row["Sender"] != row["Receiver"]:

                    G.add_edge(
                        row["Sender"],
                        row["Receiver"]
                    )

    # --------------------------------------------------------
    # Add people from FIR records
    # --------------------------------------------------------

    if "fir_police" in data:

        fir_df = data["fir_police"]

        if "Person" in fir_df.columns:

            for person in fir_df["Person"].dropna().unique():

                G.add_node(person)

    # --------------------------------------------------------
    # Add people from surveillance
    # --------------------------------------------------------

    if "surveillance" in data:

        surveillance_df = data["surveillance"]

        if "Person" in surveillance_df.columns:

            for person in surveillance_df[
                "Person"
            ].dropna().unique():

                G.add_node(person)

    # --------------------------------------------------------
    # Add people from social media
    # --------------------------------------------------------

    if "social_media" in data:

        social_df = data["social_media"]

        if "Person" in social_df.columns:

            for person in social_df[
                "Person"
            ].dropna().unique():

                G.add_node(person)

    # --------------------------------------------------------
    # Add people from criminal history
    # --------------------------------------------------------

    if "criminal_history" in data:

        history_df = data["criminal_history"]

        if "Person" in history_df.columns:

            for person in history_df[
                "Person"
            ].dropna().unique():

                G.add_node(person)

    # ========================================================
    # CHECK PERSON
    # ========================================================

    if person_name not in G:

        return None

    # ========================================================
    # CREATE FEATURES
    # ========================================================

    features = []

    people = list(G.nodes())

    for person in people:

        degree = G.degree(person)

        neighbors = list(
            G.neighbors(person)
        )

        neighbor_degrees = [
            G.degree(neighbor)
            for neighbor in neighbors
        ]

        if neighbor_degrees:

            average_neighbor_degree = (
                sum(neighbor_degrees)
                / len(neighbor_degrees)
            )

        else:

            average_neighbor_degree = 0

        clustering = nx.clustering(
            G,
            person
        )

        features.append({

            "Person":
                person,

            "Degree":
                degree,

            "Average_Neighbor_Degree":
                average_neighbor_degree,

            "Clustering":
                clustering

        })

    feature_df = pd.DataFrame(
        features
    )

    # ========================================================
    # SELECT ML FEATURES
    # ========================================================

    X = feature_df[
        [
            "Degree",
            "Average_Neighbor_Degree",
            "Clustering"
        ]
    ]

    # ========================================================
    # ISOLATION FOREST
    # ========================================================

    model = IsolationForest(

        contamination=0.10,

        random_state=42

    )

    model.fit(X)

    predictions = model.predict(X)

    anomaly_scores = model.decision_function(X)

    feature_df["Prediction"] = predictions

    feature_df["Anomaly_Score"] = anomaly_scores

    # ========================================================
    # SELECT PERSON
    # ========================================================

    person_data = feature_df[
        feature_df["Person"] == person_name
    ].iloc[0]

    raw_score = float(
        person_data["Anomaly_Score"]
    )

    # ========================================================
    # NORMALIZE TO 0-100
    # ========================================================

    min_score = float(
        feature_df["Anomaly_Score"].min()
    )

    max_score = float(
        feature_df["Anomaly_Score"].max()
    )

    if max_score == min_score:

        ai_score = 50

    else:

        normalized = (
            (raw_score - min_score)
            /
            (max_score - min_score)
        )

        ai_score = (
            1 - normalized
        ) * 100

    ai_score = round(
        float(ai_score),
        2
    )

    # ========================================================
    # ASSESSMENT
    # ========================================================

    if ai_score >= 70:

        assessment = "HIGH ANOMALY"

    elif ai_score >= 40:

        assessment = "MEDIUM ANOMALY"

    else:

        assessment = "LOW ANOMALY"

    # ========================================================
    # RETURN RESULT
    # ========================================================

    return {

        "ai_anomaly_score":
            ai_score,

        "ai_assessment":
            assessment,

        "ml_model":
            "Isolation Forest",

        "data_sources":
            [
                "FIR / Police Records",
                "CDR Records",
                "Financial Transactions",
                "Surveillance Reports",
                "Social Media Intelligence",
                "Criminal History"
            ],

        "features": {

            "degree":
                int(
                    person_data["Degree"]
                ),

            "average_neighbor_degree":
                round(
                    float(
                        person_data[
                            "Average_Neighbor_Degree"
                        ]
                    ),
                    2
                ),

            "clustering":
                round(
                    float(
                        person_data["Clustering"]
                    ),
                    3
                )

        }

    }