import json

def sort_by_numb(json_str) -> list[list[str | int]]:
    """
    Accepts a string in JSON format (a list of lists, where
    the first element is a string, the second is a number) and returns
    a list sorted by descending numeric values.
    """

    data = json.loads(json_str)
    return sorted(data, key=lambda x: x[1], reverse=True)