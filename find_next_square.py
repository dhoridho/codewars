# https://www.codewars.com/kata/56269eb78ad2e4ced1000013/train/python

def find_next_square(sq):
    # Return the next square if sq is a square, -1 otherwise
    num_sqrt = sq ** 0.5 
    print(num_sqrt)
    print(type(num_sqrt))
    if int(num_sqrt) == num_sqrt:
        return (num_sqrt + 1) ** 2
    return -1

# =============================================================================

def find_next_square(sq):
    root = sq ** 0.5
    if root.is_integer():
        return (root + 1)**2
    return -1

# =============================================================================

import math


def find_next_square(sq):
    return (math.sqrt(sq) + 1) ** 2 if (math.sqrt(sq)).is_integer() else -1