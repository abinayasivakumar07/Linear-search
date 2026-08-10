# CS5303 – DAA Lab
# Ex. No. 6
# Optimal Cost Computation in Matrix Chain Multiplication
# using Dynamic Programming Technique


# ---------------------------------------------------------
# Matrix Chain Order
# ---------------------------------------------------------

def matrix_chain_order(dims):

    # Number of matrices
    n = len(dims) - 1


    # m[i][j] stores minimum multiplication cost
    # for matrices Ai to Aj
    m = [
        [0] * (n + 1)
        for _ in range(n + 1)
    ]


    # s[i][j] stores the position where
    # the optimal split occurs
    s = [
        [0] * (n + 1)
        for _ in range(n + 1)
    ]


    # -----------------------------------------------------
    # l = Length of matrix chain
    # -----------------------------------------------------

    for l in range(2, n + 1):


        # Starting matrix
        for i in range(1, n - l + 2):

            # Ending matrix
            j = i + l - 1


            # Initially set cost to infinity
            m[i][j] = float('inf')


            # Try every possible split
            for k in range(i, j):


                # Calculate multiplication cost
                cost = (
                    m[i][k]
                    + m[k + 1][j]
                    + dims[i - 1]
                    * dims[k]
                    * dims[j]
                )


                # Update minimum cost
                if cost < m[i][j]:

                    m[i][j] = cost

                    s[i][j] = k


    return m, s


# ---------------------------------------------------------
# Print Optimal Parenthesization
# ---------------------------------------------------------

def print_optimal_parens(s, i, j):

    # Only one matrix
    if i == j:

        return f"A{i}"


    # Get optimal split position
    k = s[i][j]


    # Parenthesize left part
    left = print_optimal_parens(
        s,
        i,
        k
    )


    # Parenthesize right part
    right = print_optimal_parens(
        s,
        k + 1,
        j
    )


    return f"({left} x {right})"


# ---------------------------------------------------------
# Print DP Cost Table
# ---------------------------------------------------------

def print_dp_table(m, n):

    print("\nDP Cost Table m[i][j]:")


    # Print column headings
    print(
        f'{"":>6}',
        end=""
    )


    for j in range(1, n + 1):

        print(
            f"A{j:>8}",
            end=""
        )


    print()


    # Print table rows
    for i in range(1, n + 1):

        print(
            f"A{i:<5}",
            end=""
        )


        for j in range(1, n + 1):

            # Below diagonal
            if j < i:

                print(
                    f'{"---":>9}',
                    end=""
                )

            # DP value
            else:

                print(
                    f"{m[i][j]:>9}",
                    end=""
                )


        print()


# ---------------------------------------------------------
# Matrix Dimensions
# ---------------------------------------------------------

# A1 = 10 x 30
# A2 = 30 x 5
# A3 = 5 x 60
# A4 = 60 x 10

dims = [
    10,
    30,
    5,
    60,
    10
]


# Number of matrices
n = len(dims) - 1


# ---------------------------------------------------------
# Display Matrix Dimensions
# ---------------------------------------------------------

print("Matrix Dimensions:")


for i in range(n):

    print(
        f"  A{i + 1}: "
        f"{dims[i]} x {dims[i + 1]}"
    )


# ---------------------------------------------------------
# Apply Matrix Chain Multiplication
# ---------------------------------------------------------

m, s = matrix_chain_order(dims)


# ---------------------------------------------------------
# Display Minimum Cost
# ---------------------------------------------------------

print(
    f"\nMinimum scalar multiplications: "
    f"{m[1][n]}"
)


# ---------------------------------------------------------
# Display Optimal Parenthesization
# ---------------------------------------------------------

print(
    f"Optimal parenthesization: "
    f"{print_optimal_parens(s, 1, n)}"
)


# ---------------------------------------------------------
# Display DP Table
# ---------------------------------------------------------

print_dp_table(m, n)