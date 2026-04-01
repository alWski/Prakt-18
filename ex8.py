from datetime import datetime

def log_exceptions(func):
    """
    A decorator that writes information to a log file
    about exceptions: date, time, and type of error.
    """
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            with open("errors.log", "a", encoding="utf-8") as f:
                f.write(
                    f"{datetime.now()} | {type(e).__name__} | {str(e)}\n"
                )
            raise
    return wrapper

@log_exceptions
def divide(a, b):
    return a / b

divide(10, 2)
divide(10, 0)