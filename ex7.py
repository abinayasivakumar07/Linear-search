# CS5303 – DAA Lab
# Ex. No. 7
# Solving N-Queens Problem using Backtracking


# ---------------------------------------------------------
# Check whether a queen can be placed safely
# ---------------------------------------------------------

def is_safe(board, row, col):

    # Check all previous rows
    for prev_row in range(row):

        # Get the column where queen is placed
        placed = board[prev_row]


        # Check same column
        if placed == col:

            return False


        # Check diagonal
        if abs(prev_row - row) == abs(placed - col):

            return False


    # Position is safe
    return True


# ---------------------------------------------------------
# Solve N-Queens Problem
# ---------------------------------------------------------

def solve_n_queens(n):

    # board[row] stores the column of queen
    # -1 means no queen is placed
    board = [-1] * n


    # Store all solutions
    solutions = []


    # Count number of backtracking operations
    backtrack_count = [0]


    # -----------------------------------------------------
    # Backtracking Function
    # -----------------------------------------------------

    def backtrack(row):

        # Base Case
        # All queens have been placed
        if row == n:

            # Store a copy of the board
            solutions.append(board[:])

            return


        # Try every column
        for col in range(n):

            # Check whether position is safe
            if is_safe(board, row, col):

                # Place queen
                board[row] = col


                # Move to next row
                backtrack(row + 1)


                # Remove queen
                board[row] = -1


                # Count backtracking
                backtrack_count[0] += 1


    # Start from first row
    backtrack(0)


    return solutions, backtrack_count[0]


# ---------------------------------------------------------
# Display Chess Board
# ---------------------------------------------------------

def display_board(solution, n):

    # Print top border
    print("  +" + "---+" * n)


    # Print each row
    for row in range(n):

        print("  |", end="")


        # Print each column
        for col in range(n):

            # Queen is present
            if solution[row] == col:

                print(" Q |", end="")


            # Empty position
            else:

                print(" . |", end="")


        print()


        # Print row border
        print("  +" + "---+" * n)


# ---------------------------------------------------------
# Solve N = 4, 6 and 8
# ---------------------------------------------------------

for n in [4, 6, 8]:

    # Find all solutions
    solutions, backtracks = solve_n_queens(n)


    # Display number of solutions
    print(
        f"N={n}: "
        f"{len(solutions)} solutions, "
        f"{backtracks} backtracks"
    )


    # Display all solutions only for N = 4
    if n == 4:

        print(
            f"\nAll solutions for {n}-Queens:"
        )


        # Display each solution
        for i, sol in enumerate(
            solutions,
            1
        ):

            print(
                f"\nSolution {i}: {sol}"
            )


            display_board(
                sol,
                n
            )