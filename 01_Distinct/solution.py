# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")

def solution(A):
    # Check if the array is empty
    if len(A) == 0:
        return 0

    # Sort the array in ascending order
    A.sort()

    # Count the first distinct element
    count = 1

    # Compare adjacent elements
    for i in range(1, len(A)):
        if A[i] != A[i - 1]:
            count += 1

    return count
