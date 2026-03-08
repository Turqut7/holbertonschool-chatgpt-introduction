#!/usr/bin/python3
import sys

def factorial(n):
    """
    Calculates the factorial of a number using recursion.

    Parameters:
        n (int): The number for which the factorial will be calculated.

    Returns:
        int: The factorial of the given number.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

f = factorial(int(sys.argv[1]))
print(f)
