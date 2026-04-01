from functools import reduce

def product_squares(a, b, c) -> int:
    """
    Returns the product of natural numbers on the segment [a, b],
    which are full squares and multiples of the number c.
    It uses reduce() and an anonymous function.
    """
    nums = filter(lambda x: int(x**0.5) ** 2 == x and x % c == 0, range(a, b + 1))
    return reduce(lambda x, y: x * y, nums, 1)

a = int(input())
b = int(input())
c = int(input())
print(product_squares(a, b, c))