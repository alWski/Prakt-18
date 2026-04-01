import json

def to_json(func):
    """
    A decorator that converts
    the value returned by the function to a string in JSON format.
    """
    def wrapper(*args, **kwargs):
        return json.dumps(func(*args, **kwargs))
    return wrapper

@to_json
def get_number():
    return 10

@to_json
def get_list():
    return [1, 2, 3]

print(get_list())

print(get_number())