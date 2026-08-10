# CS5303 – DAA Lab
# Ex. No. 5
# To Find Min-Max Value by Applying
# Divide and Conquer Technique

import random


# ---------------------------------------------------------
# Global Comparison Counter
# ---------------------------------------------------------

comparison_count = 0


# ---------------------------------------------------------
# Min-Max using Divide and Conquer
# ---------------------------------------------------------

def min_max_dc(arr, low, high):

    global comparison_count


    # Base Case: Only one element
    if low == high:

        return arr[low], arr[low]


    # Base Case: Two elements
    if high == low + 1:

        comparison_count += 1


        if arr[low] < arr[high]:

            return arr[low], arr[high]

        return arr[high], arr[low]


    # -----------------------------------------------------
    # Divide
    # -----------------------------------------------------

    mid = (low + high) // 2


    # Find minimum and maximum in left half
    lmin, lmax = min_max_dc(
        arr,
        low,
        mid
    )


    # Find minimum and maximum in right half
    rmin, rmax = min_max_dc(
        arr,
        mid + 1,
        high
    )


    # -----------------------------------------------------
    # Conquer / Combine
    # -----------------------------------------------------

    # Compare minimum values
    comparison_count += 1

    if lmin < rmin:

        overall_min = lmin

    else:

        overall_min = rmin


    # Compare maximum values
    comparison_count += 1

    if lmax > rmax:

        overall_max = lmax

    else:

        overall_max = rmax


    return overall_min, overall_max


# ---------------------------------------------------------
# Naive Method
# ---------------------------------------------------------

def min_max_naive(arr):

    # Initially first element is both min and max
    mn = arr[0]

    mx = arr[0]

    comps = 0


    # Check remaining elements
    for x in arr[1:]:

        # Compare with minimum
        comps += 1

        if x < mn:

            mn = x


        # Compare with maximum
        comps += 1

        if x > mx:

            mx = x


    return mn, mx, comps


# ---------------------------------------------------------
# Demonstration on Small Array
# ---------------------------------------------------------

arr = [
    3, 1, 7, 4, 9,
    2, 8, 5, 6, 0
]


# Reset comparison counter
comparison_count = 0


# Apply Divide and Conquer
mn, mx = min_max_dc(
    arr,
    0,
    len(arr) - 1
)


# Store number of comparisons
dc_comps = comparison_count


# Apply Naive Method
_, _, naive_comps = min_max_naive(arr)


# Display results
print(f"Array: {arr}")

print(f"Min: {mn}")

print(f"Max: {mx}")

print(f"D&C Comparisons: {dc_comps}")

print(f"Naive Comparisons: {naive_comps}")


# ---------------------------------------------------------
# Performance Analysis
# ---------------------------------------------------------

print()


print(
    f'{"Size":>8} '
    f'{"DC Comps":>12} '
    f'{"Naive Comps":>14} '
    f'{"Formula 3n/2-2":>16}'
)


print("-" * 56)


# Test different array sizes
for size in [10, 100, 1000, 10000]:

    # Generate random array
    arr = [
        random.randint(1, 10000)
        for _ in range(size)
    ]


    # Reset comparison counter
    comparison_count = 0


    # Divide and Conquer
    mn, mx = min_max_dc(
        arr,
        0,
        len(arr) - 1
    )


    # Store D&C comparisons
    dc = comparison_count


    # Naive method
    _, _, naive = min_max_naive(arr)


    # Theoretical comparison formula
    formula = (3 * size // 2) - 2


    # Display results
    print(
        f'{size:>8} '
        f'{dc:>12} '
        f'{naive:>14} '
        f'{formula:>16}'
    )