# CS5303 – DAA Lab
# Ex. No. 9
# Efficient Bin Packing using Approximation Algorithm


# ---------------------------------------------------------
# First Fit Algorithm
# ---------------------------------------------------------

def first_fit(items, capacity=1.0):

    # Store remaining space in each bin
    bins = []

    # Store items placed in each bin
    bin_contents = []


    # Process each item
    for item in items:

        # Initially item is not placed
        placed = False


        # Check every existing bin
        for i, space in enumerate(bins):

            # If item fits into the bin
            if space >= item:

                # Reduce remaining space
                bins[i] -= item

                # Add item to bin
                bin_contents[i].append(item)

                # Item has been placed
                placed = True

                # Stop checking other bins
                break


        # If item cannot fit in any existing bin
        if not placed:

            # Create a new bin
            bins.append(capacity - item)

            # Add item to new bin
            bin_contents.append([item])


    return bin_contents


# ---------------------------------------------------------
# First Fit Decreasing Algorithm
# ---------------------------------------------------------

def first_fit_decreasing(items, capacity=1.0):

    # Sort items in decreasing order
    sorted_items = sorted(
        items,
        reverse=True
    )

    # Apply First Fit
    return first_fit(
        sorted_items,
        capacity
    )


# ---------------------------------------------------------
# Best Fit Decreasing Algorithm
# ---------------------------------------------------------

def best_fit_decreasing(items, capacity=1.0):

    # Sort items in decreasing order
    sorted_items = sorted(
        items,
        reverse=True
    )


    # Store remaining space
    bins = []


    # Store items in each bin
    bin_contents = []


    # Process each item
    for item in sorted_items:

        # No bin selected initially
        best_idx = -1

        # Best remaining space
        best_space = float('inf')


        # Check every existing bin
        for i, space in enumerate(bins):

            # Check whether item fits
            if space >= item:

                # Calculate remaining space
                remaining = space - item


                # Select bin with minimum remaining space
                if remaining < best_space:

                    best_space = remaining

                    best_idx = i


        # If a suitable bin was found
        if best_idx >= 0:

            # Place item in selected bin
            bins[best_idx] -= item

            bin_contents[best_idx].append(item)


        # Otherwise create a new bin
        else:

            bins.append(
                capacity - item
            )

            bin_contents.append(
                [item]
            )


    return bin_contents


# ---------------------------------------------------------
# Display Bin Contents
# ---------------------------------------------------------

def display_bins(label, bins):

    # Display algorithm name and number of bins
    print(
        f"\n{label}: {len(bins)} bins"
    )


    # Display every bin
    for i, b in enumerate(bins, 1):

        # Calculate used capacity
        used = sum(b)


        # Create visual bar
        bar = "#" * int(used * 20)


        # Display bin information
        print(
            f"  Bin {i}: "
            f"{[round(x, 1) for x in b]} "
            f"| Used: {used:.1f} "
            f"[{bar:<20}]"
        )


# ---------------------------------------------------------
# Input Items
# ---------------------------------------------------------

items = [
    0.5,
    0.7,
    0.3,
    0.9,
    0.2,
    0.6,
    0.8,
    0.4,
    0.1,
    0.5
]


# Bin capacity
capacity = 1.0


# ---------------------------------------------------------
# Calculate Lower Bound
# ---------------------------------------------------------

# Total size of all items
total_size = sum(items)


# Ceiling of total size / capacity
lower_bound = -(
    -total_size // capacity
)


# ---------------------------------------------------------
# Display Input Information
# ---------------------------------------------------------

print(
    f"Items: {items}"
)

print(
    f"Capacity: {capacity}"
)

print(
    f"Sum of items: {sum(items)}"
)

print(
    f"Lower bound on bins: {int(lower_bound)}"
)


# ---------------------------------------------------------
# Apply Approximation Algorithms
# ---------------------------------------------------------

# First Fit
ff_bins = first_fit(items)


# First Fit Decreasing
ffd_bins = first_fit_decreasing(items)


# Best Fit Decreasing
bfd_bins = best_fit_decreasing(items)


# ---------------------------------------------------------
# Display Results
# ---------------------------------------------------------

display_bins(
    "First Fit (FF)",
    ff_bins
)


display_bins(
    "First Fit Decreasing (FFD)",
    ffd_bins
)


display_bins(
    "Best Fit Decreasing (BFD)",
    bfd_bins
)


# ---------------------------------------------------------
# Summary
# ---------------------------------------------------------

print(
    f"\nSummary: "
    f"Lower Bound={int(lower_bound)}, "
    f"FF={len(ff_bins)}, "
    f"FFD={len(ffd_bins)}, "
    f"BFD={len(bfd_bins)}"
)