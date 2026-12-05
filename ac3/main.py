"""
Question: Implement AC-3 for all 33 districts of Telangana and solve the district map coloring problem using CSP.
"""

from collections import deque
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

districts = [
    "Adilabad",
    "Bhadradri Kothagudem",
    "Hanamkonda",
    "Hyderabad",
    "Jagtial",
    "Jangaon",
    "Jayashankar Bhupalpally",
    "Jogulamba Gadwal",
    "Kamareddy",
    "Karimnagar",
    "Khammam",
    "Kumuram Bheem",
    "Mahabubabad",
    "Mahabubnagar",
    "Mancherial",
    "Medak",
    "Medchal-Malkajgiri",
    "Mulugu",
    "Nagarkurnool",
    "Nalgonda",
    "Narayanpet",
    "Nirmal",
    "Nizamabad",
    "Peddapalli",
    "Rajanna Sircilla",
    "Rangareddy",
    "Sangareddy",
    "Siddipet",
    "Suryapet",
    "Vikarabad",
    "Wanaparthy",
    "Warangal",
    "Yadadri Bhuvanagiri"
]

print("Total districts:", len(districts))

"""Define adjacent districts"""

edges = [
    ("Adilabad", "Kumuram Bheem"),
    ("Adilabad", "Nirmal"),
    ("Kumuram Bheem", "Mancherial"),
    ("Kumuram Bheem", "Nirmal"),
    ("Mancherial", "Nirmal"),
    ("Mancherial", "Jagtial"),
    ("Mancherial", "Peddapalli"),
    ("Nirmal", "Nizamabad"),
    ("Nirmal", "Jagtial"),
    ("Nizamabad", "Kamareddy"),
    ("Nizamabad", "Jagtial"),
    ("Jagtial", "Rajanna Sircilla"),
    ("Jagtial", "Karimnagar"),
    ("Jagtial", "Peddapalli"),
    ("Rajanna Sircilla", "Karimnagar"),
    ("Rajanna Sircilla", "Siddipet"),
    ("Peddapalli", "Karimnagar"),
    ("Peddapalli", "Jayashankar Bhupalpally"),
    ("Karimnagar", "Siddipet"),
    ("Karimnagar", "Jayashankar Bhupalpally"),
    ("Siddipet", "Kamareddy"),
    ("Siddipet", "Medak"),
    ("Siddipet", "Jangaon"),
    ("Siddipet", "Yadadri Bhuvanagiri"),
    ("Siddipet", "Hanamkonda"),
    ("Kamareddy", "Medak"),
    ("Kamareddy", "Sangareddy"),
    ("Medak", "Sangareddy"),
    ("Sangareddy", "Vikarabad"),
    ("Sangareddy", "Medchal-Malkajgiri"),
    ("Sangareddy", "Rangareddy"),
    ("Medchal-Malkajgiri", "Hyderabad"),
    ("Medchal-Malkajgiri", "Rangareddy"),
    ("Hyderabad", "Rangareddy"),
    ("Rangareddy", "Vikarabad"),
    ("Rangareddy", "Mahabubnagar"),
    ("Rangareddy", "Nagarkurnool"),
    ("Vikarabad", "Mahabubnagar"),
    ("Vikarabad", "Narayanpet"),
    ("Mahabubnagar", "Narayanpet"),
    ("Mahabubnagar", "Wanaparthy"),
    ("Mahabubnagar", "Nagarkurnool"),
    ("Narayanpet", "Wanaparthy"),
    ("Wanaparthy", "Jogulamba Gadwal"),
    ("Wanaparthy", "Nagarkurnool"),
    ("Jogulamba Gadwal", "Nagarkurnool"),
    ("Nagarkurnool", "Nalgonda"),
    ("Nalgonda", "Suryapet"),
    ("Nalgonda", "Yadadri Bhuvanagiri"),
    ("Suryapet", "Yadadri Bhuvanagiri"),
    ("Suryapet", "Khammam"),
    ("Khammam", "Bhadradri Kothagudem"),
    ("Khammam", "Mahabubabad"),
    ("Bhadradri Kothagudem", "Jayashankar Bhupalpally"),
    ("Bhadradri Kothagudem", "Mulugu"),
    ("Mahabubabad", "Mulugu"),
    ("Mahabubabad", "Warangal"),
    ("Mahabubabad", "Jangaon"),
    ("Mulugu", "Jayashankar Bhupalpally"),
    ("Mulugu", "Warangal"),
    ("Jayashankar Bhupalpally", "Warangal"),
    ("Warangal", "Hanamkonda"),
    ("Warangal", "Jangaon"),
    ("Hanamkonda", "Jangaon"),
    ("Jangaon", "Yadadri Bhuvanagiri")
]

graph = nx.Graph()

graph.add_nodes_from(districts)
graph.add_edges_from(edges)

print("Districts:", graph.number_of_nodes())
print("Adjacency constraints:", graph.number_of_edges())

"""Initialize color domains"""

colors = ["Red", "Green", "Blue", "Yellow"]

domains = {
    district: colors.copy()
    for district in districts
}

print("Initial domain of Hyderabad:")
print(domains["Hyderabad"])

"""Implement REVISE
The REVISE function removes unsupported colors from the domain of the first district.
"""

def revise(domains, a, b):

    revised = False

    for color in domains[a].copy():

        supported = any(
            color != other_color
            for other_color in domains[b]
        )

        if not supported:

            domains[a].remove(color)
            revised = True

    return revised

"""Implement AC-3"""

def ac3(domains):

    queue = deque()

    for a, b in graph.edges():

        queue.append((a, b))
        queue.append((b, a))

    while queue:

        a, b = queue.popleft()

        if revise(domains, a, b):

            if len(domains[a]) == 0:
                return False

            for neighbor in graph.neighbors(a):

                if neighbor != b:
                    queue.append((neighbor, a))

    return True

"""arc consistency"""

test_domains = {
    district: colors.copy()
    for district in districts
}

test_domains["Hyderabad"] = ["Red"]

print("Before AC-3:")

for neighbor in graph.neighbors("Hyderabad"):
    print(neighbor, test_domains[neighbor])

ac3(test_domains)

print("\nAfter AC-3:")

for neighbor in graph.neighbors("Hyderabad"):
    print(neighbor, test_domains[neighbor])

"""Backtracking with AC-3"""

def solve(domains):

    if not ac3(domains):
        return None

    if all(len(domains[d]) == 1 for d in districts):

        return {
            d: domains[d][0]
            for d in districts
        }

    remaining = [
        d for d in districts
        if len(domains[d]) > 1
    ]

    district = min(
        remaining,
        key=lambda d: (
            len(domains[d]),
            -graph.degree(d)
        )
    )

    for color in domains[district]:

        new_domains = {
            d: values.copy()
            for d, values in domains.items()
        }

        new_domains[district] = [color]

        result = solve(new_domains)

        if result is not None:
            return result

    return None


solution = solve(domains)

if solution is not None:

    print("Coloring solution found!\n")

    for district in districts:
        print(district, ":", solution[district])

else:
    print("No valid coloring found.")

"""Validate the coloring"""

if solution is not None:

    conflicts = []

    for a, b in graph.edges():

        if solution[a] == solution[b]:
            conflicts.append((a, b))

    print("Total districts colored:", len(solution))
    print("Colors used:", len(set(solution.values())))
    print("Number of conflicts:", len(conflicts))
    print("Valid coloring:", len(conflicts) == 0)

else:
    print("No solution to validate.")

"""Visualize the district graph"""

if solution is not None:

    plt.figure(figsize=(18, 14))

    positions = nx.spring_layout(
        graph,
        seed=42,
        k=1.5,
        iterations=200
    )

    node_colors = [
        solution[d].lower()
        for d in graph.nodes()
    ]

    nx.draw(
        graph,
        positions,
        with_labels=True,
        node_color=node_colors,
        node_size=2200,
        font_size=8,
        edge_color="gray",
        edgecolors="black"
    )

    plt.title("Telangana District Coloring Using AC-3 and CSP")

    plt.savefig(
        "telangana_graph_coloring.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

"""Save the final results"""

if solution is not None:

    results = pd.DataFrame({
        "District": districts,
        "Assigned_Color": [
            solution[d] for d in districts
        ]
    })

    display(results)

    results.to_csv(
        "telangana_district_coloring.csv",
        index=False
    )

    from google.colab import files

    files.download("telangana_district_coloring.csv")
    files.download("telangana_graph_coloring.png")


"""
Colab Link : https://colab.research.google.com/drive/1SG4D6qecm8_DQGL8P7f-Vqn1osOaCiWt#scrollTo=JjA157Nh-c3i

"""