import json

def to_format(fmt=None):
    """
    A decorator that converts the function
    's return value to JSON, XML, or YAML format.
    By default (fmt=None), JSON is used.
    """
    def decorator(func):

        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            if fmt == "xml":
                return "<root>" + "".join(f"<{k}>{v}</{k}>" for k, v in result.items()) + "</root>"

            if fmt == "yaml":
                return "\n".join(f"{k}: {v}" for k, v in result.items())

            return json.dumps(result)

        return wrapper

    return decorator

@to_format()
def get_data():
    return {"name": "Alice", "age": 25}

print(get_data())

@to_format("xml")
def get_data():
    return {"name": "Alice", "age": 25}

print(get_data())

@to_format("yaml")
def get_data():
    return {"name": "Alice", "age": 25}

print(get_data())