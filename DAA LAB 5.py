import random

# Global counter for Divide & Conquer comparisons
comparison_count = 0


def min_max_dc(arr, low, high):
    global comparison_count

    # Base case: Single element
    if low == high:
        return arr[low], arr[low]

    # Base case: Two elements
    if high == low + 1:
        comparison_count += 1
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide
    mid = (low + high) // 2

    # Conquer
    lmin, lmax = min_max_dc(arr, low, mid)
    rmin, rmax = min_max_dc(arr, mid + 1, high)

    # Combine results
    comparison_count += 1
    overall_min = lmin if lmin < rmin else rmin

    comparison_count += 1
    overall_max = lmax if lmax > rmax else rmax

    return overall_min, overall_max


def min_max_naive(arr):
    mn = mx = arr[0]
    comps = 0

    for x in arr[1:]:
        comps += 1
        if x < mn:
            mn = x

        comps += 1
        if x > mx:
            mx = x

    return mn, mx, comps


# ---------------- Example ----------------
arr = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]

comparison_count = 0
mn, mx = min_max_dc(arr, 0, len(arr) - 1)
dc_comps = comparison_count

_, _, naive_comps = min_max_naive(arr)

print("Array:", arr)
print("Minimum Value:", mn)
print("Maximum Value:", mx)
print("Divide & Conquer Comparisons:", dc_comps)
print("Naive Comparisons:", naive_comps)

# ---------------- Performance Analysis ----------------
print("\nPerformance Analysis")
print("{:<10} {:<15} {:<18} {:<18}".format(
    "Size", "DC Comparisons", "Naive Comparisons", "3n/2 - 2"))
print("-" * 65)

for size in [10, 100, 1000, 10000]:
    arr = [random.randint(1, 10000) for _ in range(size)]

    comparison_count = 0
    mn, mx = min_max_dc(arr, 0, len(arr) - 1)
    dc = comparison_count

    _, _, naive = min_max_naive(arr)

    formula = (3 * size // 2) - 2

    print("{:<10} {:<15} {:<18} {:<18}".format(
        size, dc, naive, formula))