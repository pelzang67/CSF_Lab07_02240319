import time

def bubble_sort_stats(arr):
    comparisons = swaps = 0
    n = len(arr)
    start = time.time()
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
    end = time.time()
    return comparisons, swaps, end - start

# Example dataset
arr = [64, 34, 25, 12, 22, 11, 90]
c, s, t = bubble_sort_stats(arr.copy())
print(f"Bubble Sort -> Comparisons: {c}, Swaps: {s}, Time: {t:.6f} sec")
