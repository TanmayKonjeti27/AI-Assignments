# Dijkstra's Algorithm Using Python

## Project Description

This project implements **Dijkstra's Shortest Path Algorithm** using Python.

Dijkstra's algorithm is used to find the shortest distance from a starting node to all other nodes in a weighted graph. It works by selecting the node with the smallest known distance and checking whether a shorter path can be found through that node.

The program uses Python's `heapq` module for the priority queue and `defaultdict` to store the graph.

## Objective

The main objectives of this project are:

* Create a weighted graph.
* Add connections between different nodes.
* Select a starting node.
* Find the shortest distance from the starting node to all other nodes.
* Display the final shortest distances.

## Technologies Used

* Python 3
* `heapq`
* `collections.defaultdict`

## Concepts Used

### Graph

A graph consists of nodes and edges.

* **Nodes** represent different points in the graph.
* **Edges** represent connections between nodes.
* **Weights** represent the cost or distance between two connected nodes.

In this program, the graph is **undirected**, which means an edge can be travelled in both directions.

### Adjacency List

The graph is stored using an adjacency list:

python
self.graph = defaultdict(list)


Each node stores its neighboring nodes along with the weight of the connection.

For example:

python
g.add_edge(0, 1, 4)


adds a connection between node `0` and node `1` with a weight of `4`.

### defaultdict

The program uses:

python
defaultdict(list)


`defaultdict` automatically creates an empty list when a node is not already present in the graph.

This makes it easier to add neighboring nodes without checking whether the node already exists.

### Priority Queue

A priority queue is used to keep track of the nodes that need to be processed.

The queue stores values in this format:


(distance, node)


For example:

python
pq = [(0, start)]


means that the starting node currently has a distance of `0`.

The `heapq` module removes the item with the smallest distance first:

python
d, node = heapq.heappop(pq)


When a shorter distance is found, the new value is added to the queue:

python
heapq.heappush(pq, (dist[nei], nei))


## How the Algorithm Works

The algorithm starts with a source node.

Initially, the distance of the source node is set to `0`, while the distances of all other nodes are set to infinity.

The algorithm then repeatedly:

1. Takes the node with the smallest distance from the priority queue.
2. Looks at all of its neighboring nodes.
3. Calculates the distance to each neighbor.
4. Compares the new distance with the distance already stored.
5. Updates the distance if the new path is shorter.
6. Adds the updated node to the priority queue.
7. Continues until there are no more nodes to process.

The distance is calculated using:


New Distance = Current Distance + Edge Weight


If the new distance is smaller than the existing distance, the existing value is updated.

## Example

The following edges are added to the graph:


0 → 1 = 4
0 → 2 = 1
2 → 1 = 2
1 → 3 = 1
2 → 3 = 5


The algorithm starts from node `0`.

The shortest distances are:


Node 0 → 0
Node 1 → 3
Node 2 → 1
Node 3 → 4


For node `1`, the direct path from `0` has a cost of `4`. However, a shorter path is found through node `2`:


0 → 2 → 1


The total cost is:


1 + 2 = 3


For node `3`, the shortest path is:


0 → 2 → 1 → 3


The total cost is:


1 + 2 + 1 = 4


## Expected Output


{0: 0, 1: 3, 2: 1, 3: 4}


This output represents the shortest distance from node `0` to every node.

## Time Complexity

For a graph with:

* `V` = number of vertices
* `E` = number of edges

The time complexity of Dijkstra's algorithm using a priority queue is:


O((V + E) log V)


For a connected graph, it is commonly written as:


O(E log V)


## Space Complexity

The space complexity is:


O(V + E)


This space is mainly used for storing the graph, distances, and priority queue.
