def fib(num):
    if num <= 1:
        return num
    else:
        return fib(num - 1) + fib(num - 2)

def generate_fib(num):
    val = 1

    while val <= num:
        yield fib(val)
        val += 1