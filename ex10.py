import time

def limit_calls(max_calls, period, max_time):
    """
    Limits:
    - the number of function calls per time period
    - the maximum execution time of the function

    max_calls — maximum calls
    period — time interval (sec)
    max_time — maximum execution time of the function (sec)
    """
    def decorator(func):
        calls = []

        def wrapper(*args, **kwargs):
            nonlocal calls

            now = time.time()

            calls = [t for t in calls if now - t < period]

            if len(calls) >= max_calls:
                raise Exception("Превышено количество вызовов")

            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()

            if end - start > max_time:
                raise Exception("Превышено время выполнения")

            calls.append(now)
            return result

        return wrapper
    return decorator

@limit_calls(max_calls=3, period=5, max_time=1)
def test(x):
    time.sleep(x)
    return x


print(test(0.5))
print(test(0.5))
print(test(0.5))
print(test(0.5))