# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")

def solution(A):
    # Initialize pointers at both ends
    left = 0
    right = len(A) - 1

    count = 0

    while left <= right:

        # Find the largest remaining absolute value
        current = max(abs(A[left]), abs(A[right]))

        # Count the distinct absolute value
        count += 1

        # Skip matching values from the left
        while left <= right and abs(A[left]) == current:
            left += 1

        # Skip matching values from the right
        while left <= right and abs(A[right]) == current:
            right -= 1

    return count
