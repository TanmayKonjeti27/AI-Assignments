import heapq

ROADS = [
    ("Delhi", "Chandigarh", 245), ("Delhi", "Jaipur", 280),
    ("Delhi", "Agra", 230), ("Delhi", "Lucknow", 555),
    ("Jaipur", "Agra", 240), ("Jaipur", "Ahmedabad", 660),
    ("Agra", "Lucknow", 335), ("Agra", "Gwalior", 120),
    ("Gwalior", "Bhopal", 420), ("Lucknow", "Varanasi", 320),
    ("Varanasi", "Kolkata", 680), ("Ahmedabad", "Mumbai", 530),
    ("Ahmedabad", "Indore", 400), ("Indore", "Bhopal", 190),
    ("Indore", "Mumbai", 585), ("Bhopal", "Nagpur", 350),
    ("Nagpur", "Hyderabad", 500), ("Nagpur", "Raipur", 290),
    ("Raipur", "Bhubaneswar", 550), ("Mumbai", "Pune", 150),
    ("Mumbai", "Goa", 590), ("Pune", "Hyderabad", 560),
    ("Pune", "Bangalore", 840), ("Goa", "Bangalore", 560),
    ("Hyderabad", "Bangalore", 570), ("Hyderabad", "Vijayawada", 270),
    ("Vijayawada", "Chennai", 440), ("Vijayawada", "Visakhapatnam", 350),
    ("Visakhapatnam", "Bhubaneswar", 440), ("Bhubaneswar", "Kolkata", 440),
    ("Bangalore", "Chennai", 345), ("Bangalore", "Mysuru", 145),
    ("Bangalore", "Kochi", 550), ("Kochi", "Thiruvananthapuram", 210),
]

CITY_STATE = {
    "Delhi": "Delhi", "Chandigarh": "Chandigarh", "Jaipur": "Rajasthan",
    "Agra": "Uttar Pradesh", "Lucknow": "Uttar Pradesh",
    "Varanasi": "Uttar Pradesh", "Gwalior": "Madhya Pradesh",
    "Bhopal": "Madhya Pradesh", "Indore": "Madhya Pradesh",
    "Ahmedabad": "Gujarat", "Mumbai": "Maharashtra", "Pune": "Maharashtra",
    "Nagpur": "Maharashtra", "Raipur": "Chhattisgarh",
    "Bhubaneswar": "Odisha", "Kolkata": "West Bengal", "Goa": "Goa",
    "Bangalore": "Karnataka", "Mysuru": "Karnataka",
    "Hyderabad": "Telangana", "Vijayawada": "Andhra Pradesh",
    "Visakhapatnam": "Andhra Pradesh", "Chennai": "Tamil Nadu",
    "Kochi": "Kerala", "Thiruvananthapuram": "Kerala",
}

def state_route(path):
    states = []
    for city in path:
        s = CITY_STATE[city]
        if not states or states[-1] != s:  # skip consecutive duplicates
            states.append(s)
    return states


def build_graph(roads):
    graph = {}
    for a, b, km in roads:
        graph.setdefault(a, []).append((b, km))
        graph.setdefault(b, []).append((a, km))
    return graph


def dijkstra(graph, source, target):
    dist = {city: float("inf") for city in graph}
    prev = {}
    dist[source] = 0
    heap = [(0, source)]  # (distance so far, city)

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # stale entry
        if u == target:
            break
        for v, km in graph[u]:
            nd = d + km
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))

    if dist[target] == float("inf"):
        return None, float("inf")

    path, node = [target], target
    while node != source:
        node = prev[node]
        path.append(node)
    return path[::-1], dist[target]



graph = build_graph(ROADS)
print("Cities:", ", ".join(sorted(graph)))

src = input("From: ").strip().title()
dst = input("To:   ").strip().title()
if src not in graph or dst not in graph:
    print("Unknown city.")
else:
    path, km = dijkstra(graph, src, dst)
    if path is None:
        print("No route found.")
    else:
        print("\nCity route:")
        print(" -> ".join(f"{c} ({CITY_STATE[c]})" for c in path))
        print(f"\nTotal distance: {km} km")