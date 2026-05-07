from datetime import datetime
from functools import wraps

current_time = datetime.now().strftime("%H:%M")

def logger(func):
    wraps(func)
    def wrapper(*args, **kwargs):
        message = f"[{current_time}] Викликано функцію {func.__name__}"
        print(message)

        with open ("logs.txt", "a", encoding="utf-8") as file:
            file.write(message + "\n")

        return func(*args, **kwargs)

    return wrapper


@logger
def helloworld():
    print("Hello World")


@logger
def greet(name):
    print(f"Hello, {name}")

helloworld()
greet("Kirill")

def chunked(iterable, n ):
    if n <= 0:
        raise ValueError("Розмір чанка має бути більше 0!")
    chunk = []

    for item in iterable:
        chunk.append(item)

        if len(chunk) == n:
            yield chunk
            chunk = []


    if chunk:
        yield chunk


for chunk in chunked([1,2,3,4,5], 2):
    print(chunk)