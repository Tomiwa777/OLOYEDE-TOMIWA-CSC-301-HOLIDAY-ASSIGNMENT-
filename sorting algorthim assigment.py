import utils.transport
import utils.session
# Given list
arr = [5, 8, 16, 10, 3, 1, 4]

# -------------------------------
# Bubble Sort
# Time Complexity: O(n^2)
def bubble_sort(a):
    a = a.copy()
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


# -------------------------------
# Selection Sort
# Time Complexity: O(n^2)
def selection_sort(a):
    a = a.copy()
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a


# -------------------------------
# Insertion Sort
# Time Complexity: O(n^2)
def insertion_sort(a):
    a = a.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and key < a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# -------------------------------
# Merge Sort
# Time Complexity: O(n log n)
def merge_sort(a):
    if len(a) <= 1:
        return a

    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# -------------------------------
# Quick Sort
# Time Complexity: O(n log n) average
def quick_sort(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    left = [x for x in a if x < pivot]
    middle = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


# -------------------------------
# Testing all algorithms
print("Original list:", arr)
print("Bubble Sort:", bubble_sort(arr))
print("Selection Sort:", selection_sort(arr))
print("Insertion Sort:", insertion_sort(arr))
print("Merge Sort:", merge_sort(arr))
print("Quick Sort:", quick_sort(arr))