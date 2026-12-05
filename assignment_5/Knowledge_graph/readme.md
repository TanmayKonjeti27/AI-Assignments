# Assignment 3 – Knowledge Graphs

## Aim
To understand Knowledge Graphs, explore tools used to build them, and implement a simple Knowledge Graph using Python.

## What is a Knowledge Graph?
A Knowledge Graph represents information using entities and relationships. It connects different pieces of information and helps computers understand how they are related.

## Components
1. **Nodes:** Represent entities such as people, places and objects.
2. **Edges:** Represent relationships between entities.
3. **Properties:** Store additional information about entities.

## Triple Representation
A Knowledge Graph represents information using:

`(Subject, Predicate, Object)`

Example:

`(Tanmay, studies, Artificial Intelligence)`

## Tools Used
- **Protégé:** Used to create ontologies and define relationships.
- **Neo4j:** Graph database for storing and querying connected information.
- **RDFLib:** Python library for creating RDF graphs.
- **GraphDB:** Used to store and manage semantic knowledge graphs.
- **NetworkX:** Python library for graph creation and analysis.

## Implementation
The Python program creates a Knowledge Graph using a list of triples.

It supports:
- Displaying all graph relationships.
- Searching information about a subject.
- Searching by relationship.
- Searching by object.
- Checking direct connections between two entities.

## How to Run
1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python knowledge_graph.py
```

## Expected Result
The program displays the Knowledge Graph and performs different queries to retrieve connected information.

## Applications
- Search engines
- Healthcare systems
- Recommendation systems
- Education
- Travel planning

## Conclusion
Knowledge Graphs represent information as connected entities and relationships. Tools such as Protégé, Neo4j and RDFLib help create, store and query knowledge graphs. The Python implementation demonstrates the basic working of a Knowledge Graph using triples.