import spacy
import networkx as nx
import matplotlib.pyplot as plt

# Load a pre-trained spaCy model (you might need to download one)
# python -m spacy download en_core_web_sm
nlp = spacy.load("en_core_web_sm")

# Sample geopolitical event text
text = """
President Macron of France met with Chancellor Scholz of Germany in Berlin today.
They discussed the ongoing conflict in Ukraine and potential sanctions against Russia.
Representatives from the United Nations were also present.
"""

# Process the text with spaCy
doc = nlp(text)

# Extract entities of interest
actors = []
organizations = []
locations = []

for ent in doc.ents:
    if ent.label_ == "PERSON":
        actors.append(ent.text)
    elif ent.label_ == "ORG":
        organizations.append(ent.text)
    elif ent.label_ == "GPE":
        locations.append(ent.text)

# Print the extracted entities
print("Actors:", actors)
print("Organizations:", organizations)
print("Locations:", locations)

# Create a simple knowledge graph using NetworkX
G = nx.Graph()

# Add nodes for actors, organizations, and locations
for actor in actors:
    G.add_node(actor, type="actor")
for org in organizations:
    G.add_node(org, type="organization")
for location in locations:
    G.add_node(location, type="location")

# Add edges to represent relationships (e.g., actor in location, actor in organization)
for actor in actors:
    for location in locations:
        G.add_edge(actor, location, relation="in")
    for org in organizations:
        G.add_edge(actor, org, relation="member_of")

for org in organizations:
    for location in locations:
        G.add_edge(org, location, relation="located_in")

# Visualize the knowledge graph (requires matplotlib)
pos = nx.spring_layout(G)  # Layout algorithm for node positioning
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue", font_size=10, font_weight="bold")
edge_labels = nx.get_edge_attributes(G, 'relation')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
plt.title("GeoPolitical Event Knowledge Graph")
plt.show()