def sum_multip(a, b, c, d) -> int:
    """
    Returns the sum of natural numbers on the segment [a, b],
    which are multiples of both c and D.
    It uses filter() and an anonymous function.
    """
    return sum(filter(lambda x: x % c == 0 and x % d == 0, range(a, b + 1)))

a = int(input())
b = int(input())
c = int(input())
d = int(input())
result = sum_multip(a, b, c, d)
print(result)