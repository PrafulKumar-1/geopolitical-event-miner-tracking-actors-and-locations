```markdown
# GeoPolitical Event Miner: Tracking Actors and Locations

## Overview

This project aims to automatically extract actors, organizations, and locations involved in geopolitical events from news articles. By leveraging Named Entity Recognition (NER) techniques, we identify and extract key entities, ultimately creating a dynamic, geolocated knowledge graph that visualizes the relationships between these entities and their involvement in global events. This allows for a more efficient and insightful understanding of complex geopolitical landscapes.

## How to Run

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd geopolitical-event-miner
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the main script:**

    ```bash
    python main.py
    ```

    *Note: You may need to configure the `main.py` file with the appropriate input data (e.g., path to news articles).*

## Example Output

The project outputs a knowledge graph (e.g., in a format like JSON or GraphML) that represents the extracted entities and their relationships.  This graph contains nodes representing actors, organizations, and locations, and edges representing their involvement in geopolitical events.  You can visualize this graph using tools like Gephi or Neo4j.  The output also includes a list of extracted entities with their corresponding types (Person, Organization, Location) and the text snippets where they were identified.
```