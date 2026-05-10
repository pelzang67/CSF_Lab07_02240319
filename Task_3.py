def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Example usage
arr = [9, 5, 1, 4, 3]
print("Original List:", arr)
insertion_sort(arr)
print("Sorted List:", arr)
