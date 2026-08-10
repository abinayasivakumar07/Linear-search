# CS5303 – DAA Lab
# Ex. No. 10
# Improving Quick Sort Efficiency using Randomized Algorithm


import random

import time

import sys


# Increase recursion limit
sys.setrecursionlimit(20000)


# Global comparison counter
comparisons = 0


# ---------------------------------------------------------
# Partition Function
# ---------------------------------------------------------

def partition(arr, low, high):

    global comparisons


    # Select last element as pivot
    pivot = arr[high]


    # Index of smaller element
    i = low - 1


    # Compare every element with pivot
    for j in range(low, high):

        comparisons += 1


        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:

            i += 1


            # Swap elements
            arr[i], arr[j] = arr[j], arr[i]


    # Place pivot at correct position
    arr[i + 1], arr[high] = (
        arr[high],
        arr[i + 1]
    )


    # Return pivot position
    return i + 1


# ---------------------------------------------------------
# Deterministic Quick Sort
# ---------------------------------------------------------

def deterministic_quicksort(arr, low, high):

    # Continue if more than one element
    if low < high:

        # Partition the array
        pi = partition(
            arr,
            low,
            high
        )


        # Sort left part
        deterministic_quicksort(
            arr,
            low,
            pi - 1
        )


        # Sort right part
        deterministic_quicksort(
            arr,
            pi + 1,
            high
        )


# ---------------------------------------------------------
# Randomized Quick Sort
# ---------------------------------------------------------

def randomized_quicksort(arr, low, high):

    # Continue if more than one element
    if low < high:

        # Select a random pivot index
        rand_idx = random.randint(
            low,
            high
        )


        # Move random pivot to the end
        arr[rand_idx], arr[high] = (
            arr[high],
            arr[rand_idx]
        )


        # Partition the array
        pi = partition(
            arr,
            low,
            high
        )


        # Sort left part
        randomized_quicksort(
            arr,
            low,
            pi - 1
        )


        # Sort right part
        randomized_quicksort(
            arr,
            pi + 1,
            high
        )


# ---------------------------------------------------------
# Run Test
# ---------------------------------------------------------

def run_test(name, sort_fn, arr):

    global comparisons


    # Create a copy of input array
    a = arr[:]


    # Reset comparison counter
    comparisons = 0


    # Start timer
    start = time.perf_counter()


    # Execute sorting algorithm
    sort_fn(
        a,
        0,
        len(a) - 1
    )


    # Calculate execution time in milliseconds
    elapsed = (
        time.perf_counter() - start
    ) * 1000


    return comparisons, elapsed


# ---------------------------------------------------------
# Input Size
# ---------------------------------------------------------

N = 5000


# ---------------------------------------------------------
# Create Test Cases
# ---------------------------------------------------------

test_cases = {

    "Random": [
        random.randint(1, 100000)
        for _ in range(N)
    ],

    "Sorted": list(range(N)),

    "Reverse": list(range(N, 0, -1)),

    "Nearly Sorted": list(range(N))
}


# ---------------------------------------------------------
# Make Nearly Sorted Array
# ---------------------------------------------------------

ns = test_cases["Nearly Sorted"]


# Perform small number of random swaps
for _ in range(N // 20):

    i = random.randint(
        0,
        N - 1
    )

    j = random.randint(
        0,
        N - 1
    )


    # Swap two elements
    ns[i], ns[j] = (
        ns[j],
        ns[i]
    )


# ---------------------------------------------------------
# Print Table Heading
# ---------------------------------------------------------

print(
    f'{"Input Type":<16} '
    f'{"DQS Comps":>12} '
    f'{"DQS Time(ms)":>14} '
    f'{"RQS Comps":>12} '
    f'{"RQS Time(ms)":>14}'
)


print("-" * 72)


# ---------------------------------------------------------
# Run All Test Cases
# ---------------------------------------------------------

for case, arr in test_cases.items():

    # Run Deterministic Quick Sort
    d_comps, d_time = run_test(
        "DQS",
        deterministic_quicksort,
        arr
    )


    # Run Randomized Quick Sort
    r_comps, r_time = run_test(
        "RQS",
        randomized_quicksort,
        arr
    )


    # Display results
    print(
        f"{case:<16} "
        f"{d_comps:>12} "
        f"{d_time:>14.2f} "
        f"{r_comps:>12} "
        f"{r_time:>14.2f}"
    )