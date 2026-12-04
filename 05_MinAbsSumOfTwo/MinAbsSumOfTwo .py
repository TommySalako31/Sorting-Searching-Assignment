# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")

def solution(A):
    # Sort the array in ascending order
    A.sort()

    # Initialize pointers at both ends
    left = 0
    right = len(A) - 1

    minimum = float('inf')

    while left <= right:

        # Calculate the sum of the selected elements
        total = A[left] + A[right]

        # Update the minimum absolute sum
        minimum = min(minimum, abs(total))

        # Zero is the smallest possible absolute sum
        if total == 0:
            return 0

        # Move the left pointer if the sum is negative
        elif total < 0:
            left += 1

        # Move the right pointer if the sum is positive
        else:
            right -= 1

    return minimum
