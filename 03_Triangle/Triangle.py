# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")

def solution(A):
    # Sort the array in ascending order
    A.sort()

    n = len(A)

    # Check each group of three consecutive elements
    for i in range(n - 2):

        # Check the triangle inequality
        if A[i] + A[i+1] > A[i+2]:
            return 1

    # No triangular triplet exists
    return 0
