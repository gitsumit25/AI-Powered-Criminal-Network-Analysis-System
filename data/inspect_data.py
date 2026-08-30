import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path
from networkx.algorithms import community

# 1. LOAD THE DATASET

data_file = Path(__file__).parent / "raw" / "crime_data.csv"

df = pd.read_csv(data_file)

# 2. BASIC DATA INSPECTION

print("Dataset shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nCrime types:")
print(df["Crime_Type"].value_counts())


# 3. INSPECT PERSON-PHONE RELATIONSHIPS

print("\nPerson-Phone relationships:")
print(df[["Person", "Phone"]].head(10))

print("\nPeople connected to each phone:")
print(
    df.groupby("Phone")["Person"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nPhones connected to each person:")
print(
    df.groupby("Person")["Phone"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nPeople associated with each phone:")
print(
    df.groupby("Phone")["Person"]
    .apply(list)
)

print("\nUnique Person-Phone relationships:")
print(
    df[["Person", "Phone"]]
    .drop_duplicates()
)

# 4. CREATE THE MAIN ZYPHORA NETWORK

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
    G.add_edge(row["Person"], row["Associated_Person"])

# 5. MAIN NETWORK INFORMATION

print("\n================ MAIN ZYPHORA NETWORK ================")

print("Total nodes:", G.number_of_nodes())
print("Total edges:", G.number_of_edges())

# 6. DEGREE ANALYSIS

print("\nMost connected entities:")

for node, degree in sorted(
    G.degree(),
    key=lambda x: x[1],
    reverse=True
):
    print(node, degree)

# 7. CREATE PERSON-TO-PERSON NETWORK

person_connections = df[
    ["Person", "Associated_Person"]
].drop_duplicates()


# Remove self-connections such as:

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

# 8. PERSON NETWORK INFORMATION

print("\n================ PERSON NETWORK ================")

print(
    "Person network nodes:",
    person_graph.number_of_nodes()
)

print(
    "Person network edges:",
    person_graph.number_of_edges()
)


print("\nPerson network edges:")
print(list(person_graph.edges()))

# 9. MOST CONNECTED PEOPLE

print("\nMost connected people:")

for person, degree in sorted(
    person_graph.degree(),
    key=lambda x: x[1],
    reverse=True
):
    print(person, degree)

# 10. COMMUNITY DETECTION

communities = community.greedy_modularity_communities(
    person_graph
)


print("\n================ DETECTED COMMUNITIES ================")

for i, group in enumerate(communities, start=1):

    print(f"\nCommunity {i}:")
    print(sorted(group))

#10 draw the person network

# 11. VISUALIZE PERSON NETWORK + COMMUNITIES

plt.figure(figsize=(14, 10))

# Find positions for the nodes
pos = nx.spring_layout(person_graph, seed=42)

# Create a color for each community
community_colors = {}

for community_id, group in enumerate(communities):
    for person in group:
        community_colors[person] = community_id

# Get the color value for every node
node_colors = [
    community_colors.get(person, 0)
    for person in person_graph.nodes()
]

# Make highly connected people larger
node_sizes = [
    300 + person_graph.degree(person) * 150
    for person in person_graph.nodes()
]

# Draw the network
nx.draw_networkx_edges(
    person_graph,
    pos,
    alpha=0.4
)

nx.draw_networkx_nodes(
    person_graph,
    pos,
    node_size=node_sizes,
    node_color=node_colors,
    cmap=plt.cm.tab10,
    alpha=0.9
)

nx.draw_networkx_labels(
    person_graph,
    pos,
    font_size=8
)

plt.title("ZYPHORA - Person Network Communities")
plt.axis("off")
plt.show()

#gives the data of the person

person_name = input("\nEnter a person to investigate: ")
person_data = df[
    df["Person"].str.lower() == person_name.strip().lower()
]

if person_data.empty:
    print("Person not found.")
else:
    print("\n========== INVESTIGATION ==========")
    print("Person:", person_data["Person"].iloc[0])

    print("\nPhones:")
    print(person_data["Phone"].unique())

    print("\nVehicles:")
    print(person_data["Vehicle"].unique())

    print("\nCases:")
    print(person_data["Case_ID"].unique())

    print("\nLocations:")
    print(person_data["Location"].unique())

    print("\nAssociated People:")
    print(person_data["Associated_Person"].unique())