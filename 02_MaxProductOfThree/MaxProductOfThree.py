# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")

def solution(A):
    # Sort the array in ascending order
    A.sort()

    n = len(A)

    # Product of the three largest numbers
    product1 = A[n-1] * A[n-2] * A[n-3]

    # Product of the two smallest and largest numbers
    product2 = A[0] * A[1] * A[n-1]

    # Return the maximum possible product
    return max(product1, product2)
