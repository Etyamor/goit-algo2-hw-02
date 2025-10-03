def min_max(arr, left, right):
    if left == right:
        return arr[left], arr[left]

    mid = (left + right) // 2
    min1, max1 = min_max(arr, left, mid)
    min2, max2 = min_max(arr, mid + 1, right)

    return min(min1, min2), max(max1, max2)

# Example usage:
arr = [3, 5, 1, 8, 2, 7, 4, 6]
minimum, maximum = min_max(arr, 0, len(arr) - 1)
print(f"Minimum: {minimum}, Maximum: {maximum}")