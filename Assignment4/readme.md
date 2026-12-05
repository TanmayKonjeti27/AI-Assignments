# Telangana District Map Coloring Using AC-3 and CSP

## 1. Project Overview

This project implements the **Map Coloring Problem** for all 33 districts of Telangana using Constraint Satisfaction Problems (CSP) and the AC-3 (Arc Consistency Algorithm 3) algorithm.

The objective is to assign a color to each district such that no two adjacent districts have the same color.

The project uses four colors: Red, Green, Blue, and Yellow.

The AC-3 algorithm is used to maintain arc consistency by removing unsupported color values from the domains. Backtracking search combined with AC-3 is used to find a valid coloring solution.

## 2. Problem Statement

Implement AC-3 for all 33 districts of Telangana and solve the district map coloring problem using CSP.

### Objectives

- Represent all 33 Telangana districts as variables.
- Define adjacency relationships between neighboring districts.
- Assign a domain of four possible colors to every district.
- Implement the REVISE function to remove inconsistent values.
- Implement the AC-3 algorithm to maintain arc consistency.
- Use backtracking search with AC-3 to find a valid solution.
- Validate the final coloring by checking adjacency constraints.
- Visualize the district graph using NetworkX and Matplotlib.
- Export the final coloring results into a CSV file.

## 3. Technologies Used

- Python
- NetworkX
- Matplotlib
- Pandas
- Collections (Deque)
- Google Colab

## 4. Constraint Satisfaction Problem (CSP) Formulation

The map coloring problem is represented as a CSP using three components.

### A. Variables

Each district of Telangana is considered a variable.

There are 33 variables:

Adilabad, Bhadradri Kothagudem, Hanamkonda, Hyderabad, Jagtial, Jangaon, Jayashankar Bhupalpally, Jogulamba Gadwal, Kamareddy, Karimnagar, Khammam, Kumuram Bheem, Mahabubabad, Mahabubnagar, Mancherial, Medak, Medchal-Malkajgiri, Mulugu, Nagarkurnool, Nalgonda, Narayanpet, Nirmal, Nizamabad, Peddapalli, Rajanna Sircilla, Rangareddy, Sangareddy, Siddipet, Suryapet, Vikarabad, Wanaparthy, Warangal, and Yadadri Bhuvanagiri.

### B. Domains

Each district can be assigned one of the following four colors:

- Red
- Green
- Blue
- Yellow

Initially, every district has all four colors in its domain.

### C. Constraints

Two adjacent districts must have different colors.

For example:

- Hyderabad ≠ Rangareddy
- Hyderabad ≠ Medchal-Malkajgiri
- Adilabad ≠ Nirmal
- Warangal ≠ Hanamkonda

The constraint can be represented as:

`Color(A) != Color(B)`

where A and B are adjacent districts.

## 5. AC-3 Algorithm

AC-3 stands for **Arc Consistency Algorithm 3**.

It checks whether every value in the domain of one variable has at least one supporting value in the domain of its neighboring variable.

### REVISE Function

The REVISE function checks an arc (A, B).

Steps:

1. Take each color from the domain of district A.
2. Check whether district B has at least one different color.
3. If no supporting color exists, remove that color from A's domain.
4. Return True if any value is removed; otherwise, return False.

### AC-3 Steps

1. Initialize a queue with all directed arcs.
2. Remove one arc (A, B) from the queue.
3. Apply the REVISE function.
4. If the domain of A changes, check whether it becomes empty.
5. If the domain becomes empty, return False.
6. Otherwise, add all neighboring arcs (C, A), except the arc involving B, back to the queue.
7. Continue until the queue becomes empty.
8. If the queue is empty without an empty domain, return True.

## 6. Backtracking Search with AC-3

AC-3 alone does not always produce a complete solution. Therefore, backtracking search is combined with AC-3.

The implementation uses:

- **MRV (Minimum Remaining Values):** Selects the district with the smallest remaining domain.
- **Degree Heuristic:** If multiple districts have the same domain size, selects the district with the highest number of neighbors.
- **Backtracking:** Assigns a color to a district and checks whether the assignment leads to a valid solution.
- **AC-3:** Propagates the constraints after each color assignment.

This process continues until all 33 districts receive a color or no valid assignment is possible.

## 7. Implementation Workflow

1. Import the required Python libraries.
2. Define all 33 Telangana districts.
3. Define the adjacency relationships between districts.
4. Construct an undirected graph using NetworkX.
5. Initialize the color domains.
6. Implement the REVISE function.
7. Implement the AC-3 algorithm.
8. Test arc consistency by assigning Red to Hyderabad.
9. Implement backtracking search with AC-3.
10. Find a valid coloring solution.
11. Validate the solution by checking all adjacency constraints.
12. Visualize the graph with different node colors.
13. Save the results as a CSV file and graph image.

## 8. Output

The program displays:

- Total number of districts: 33
- Total number of adjacency constraints.
- Initial and updated domains during AC-3 testing.
- Assigned color for each district.
- Total number of districts colored.
- Number of colors used.
- Number of conflicts.
- Whether the final coloring is valid.

### Visualization

The district graph is generated using NetworkX and Matplotlib.

Each node represents a Telangana district, and each edge represents an adjacency relationship between two districts.

Different node colors represent the assigned colors.
