def print_result(func):
    """
    A decorator that displays the result on the screen
    the function works with one parameter.
    """
    def wrapper(x):
        result = func(x)
        print(result)
        return result
    return wrapper

@print_result
def square(x):
    return x ** 2

n = int(input())
square(n)