import pandas as pd
import networkx as nx
from sklearn.ensemble import IsolationForest


def calculate_ai_anomaly(df, person_name):
    """
    Calculate an AI-based network anomaly score
    for a person using Isolation Forest.
    """

    # --------------------------------------------------------
    # BUILD PERSON NETWORK
    # --------------------------------------------------------

    connections = df[
        ["Person", "Associated_Person"]
    ].drop_duplicates()

    connections = connections[
        connections["Person"]
        != connections["Associated_Person"]
    ]

    G = nx.Graph()

    for _, row in connections.iterrows():

        G.add_edge(
            row["Person"],
            row["Associated_Person"]
        )


    # --------------------------------------------------------
    # CHECK PERSON
    # --------------------------------------------------------

    if person_name not in G:

        return None


    # --------------------------------------------------------
    # CREATE FEATURES FOR EVERY PERSON
    # --------------------------------------------------------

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

            "Person": person,

            "Degree": degree,

            "Average_Neighbor_Degree":
                average_neighbor_degree,

            "Clustering":
                clustering

        })


    feature_df = pd.DataFrame(
        features
    )


    # --------------------------------------------------------
    # SELECT ML FEATURES
    # --------------------------------------------------------

    X = feature_df[
        [
            "Degree",
            "Average_Neighbor_Degree",
            "Clustering"
        ]
    ]


    # --------------------------------------------------------
    # TRAIN ISOLATION FOREST
    # --------------------------------------------------------

    model = IsolationForest(

        contamination=0.10,

        random_state=42

    )


    model.fit(X)


    # --------------------------------------------------------
    # PREDICT ANOMALY
    # --------------------------------------------------------

    predictions = model.predict(X)

    anomaly_scores = model.decision_function(X)


    feature_df["Prediction"] = predictions

    feature_df["Anomaly_Score"] = (
        anomaly_scores
    )


    # --------------------------------------------------------
    # GET SELECTED PERSON
    # --------------------------------------------------------

    person_data = feature_df[
        feature_df["Person"] == person_name
    ].iloc[0]


    raw_score = float(
        person_data["Anomaly_Score"]
    )


    # --------------------------------------------------------
    # CONVERT SCORE TO 0-100
    # --------------------------------------------------------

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

        # Lower Isolation Forest scores
        # indicate more anomalous observations.
        ai_score = (
            1 - normalized
        ) * 100


    ai_score = round(
        float(ai_score),
        2
    )


    # --------------------------------------------------------
    # AI ASSESSMENT
    # --------------------------------------------------------

    if ai_score >= 70:

        assessment = "HIGH ANOMALY"

    elif ai_score >= 40:

        assessment = "MEDIUM ANOMALY"

    else:

        assessment = "LOW ANOMALY"


    # --------------------------------------------------------
    # RETURN RESULT
    # --------------------------------------------------------

    return {

        "ai_anomaly_score":
            ai_score,

        "ai_assessment":
            assessment,

        "ml_model":
            "Isolation Forest",

        "features": {

            "degree":
                int(person_data["Degree"]),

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