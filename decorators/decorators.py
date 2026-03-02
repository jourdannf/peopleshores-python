import time

def logger(func):
    def inner():
        start = time.time()
        func()
        time_passed = time.time() - start
        print(func.__name__, "took", time_passed, "to run")
    return inner


@logger
def fake_function():
    print("i'm in the middle of running")


fake_function()

