def count_up(s, i, j) -> int:
    """
    Returns the number of uppercase characters
    in the substring of the string s from position i to j inclusive.
    The character numbering starts from 1.
    """
    return len(list(filter(lambda x: x.isupper(), s[i - 1:j])))

s = input()
i = int(input())
j = int(input())
result = count_up(s, i, j)
print(result)