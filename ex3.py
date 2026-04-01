def count_numb(a, b, c, d) -> int:
    """
    Returns the number of natural numbers on the segment [a, b],
    which are not multiples of c and end with the digit d.
    Map() and an anonymous function are used.
    """
    return sum(map(lambda x: 1 if x % c != 0 and x % 10 == d else 0, range(a, b + 1)))

a = int(input())
b = int(input())
c = int(input())
d = int(input())
result = count_numb(a, b, c, d)
print(result)