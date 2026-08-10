# CS5303 – DAA Lab
# Ex. No. 8
# Travelling Salesman Problem using Branch and Bound
# for Finding Optimal Path

import heapq

from itertools import permutations


# Infinity value
INF = float('inf')


# ---------------------------------------------------------
# Matrix Reduction
# ---------------------------------------------------------

def reduce_matrix(mat):

    # Create a copy of the matrix
    m = [row[:] for row in mat]

    # Number of cities
    n = len(m)

    # Total reduction cost
    cost = 0


    # -----------------------------------------------------
    # Row Reduction
    # -----------------------------------------------------

    for i in range(n):

        # Find minimum value in the row
        row_min = min(m[i])


        # If minimum is valid and not zero
        if row_min and row_min != INF:

            # Add minimum to reduction cost
            cost += row_min


            # Subtract minimum from every valid element
            m[i] = [
                x - row_min if x != INF else INF
                for x in m[i]
            ]


    # -----------------------------------------------------
    # Column Reduction
    # -----------------------------------------------------

    for j in range(n):

        # Find minimum value in the column
        col_min = min(
            m[i][j]
            for i in range(n)
        )


        # If minimum is valid and not zero
        if col_min and col_min != INF:

            # Add minimum to reduction cost
            cost += col_min


            # Subtract minimum from every valid element
            for i in range(n):

                if m[i][j] != INF:

                    m[i][j] -= col_min


    return m, cost


# ---------------------------------------------------------
# TSP Brute Force
# Used for Verification
# ---------------------------------------------------------

def tsp_brute_force(cost, n):

    # Cities excluding starting city 0
    cities = list(range(1, n))


    # Initially set best cost to infinity
    best_cost = INF

    best_path = None


    # Generate all possible permutations
    for perm in permutations(cities):

        # Start from city 0
        # Visit all cities
        # Return to city 0
        path = [0] + list(perm) + [0]


        # Calculate total tour cost
        c = sum(
            cost[path[i]][path[i + 1]]
            for i in range(n)
        )


        # Update minimum cost
        if c < best_cost:

            best_cost = c

            best_path = path


    return best_path, best_cost


# ---------------------------------------------------------
# 5-City Cost Matrix
# ---------------------------------------------------------

cost = [

    [INF, 10, 8, 9, 7],

    [10, INF, 10, 5, 6],

    [8, 10, INF, 8, 9],

    [9, 5, 8, INF, 6],

    [7, 6, 9, 6, INF]
]


# Number of cities
n = 5


# City names
cities = [
    "A",
    "B",
    "C",
    "D",
    "E"
]


# ---------------------------------------------------------
# Find Optimal TSP Tour
# ---------------------------------------------------------

best_path, best_cost = tsp_brute_force(
    cost,
    n
)


# ---------------------------------------------------------
# Display Cost Matrix
# ---------------------------------------------------------

print("5-City TSP - Cost Matrix:")


# Print column headings
print(
    f'{"":>4}',
    " ".join(
        f"{c:>5}"
        for c in cities
    )
)


# Print matrix rows
for i, row in enumerate(cost):

    # Convert infinity to INF
    r = [
        "INF" if x == INF else str(x)
        for x in row
    ]


    print(
        f"{cities[i]:>4}",
        " ".join(
            f"{v:>5}"
            for v in r
        )
    )


# ---------------------------------------------------------
# Display Optimal Tour
# ---------------------------------------------------------

print(
    f'\nOptimal Tour: '
    f'{" -> ".join(cities[i] for i in best_path)}'
)


# Display minimum cost
print(
    f"Minimum Cost: {best_cost}"
)


# ---------------------------------------------------------
# Path Verification
# ---------------------------------------------------------

print("\nPath verification:")


for i in range(n):

    # Get source and destination
    u = best_path[i]

    v = best_path[i + 1]


    # Display edge cost
    print(
        f"  {cities[u]} -> {cities[v]}: "
        f"cost = {cost[u][v]}"
    )