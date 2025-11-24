
def fibo_forloop(n):
    a, b = 1, 1
    for _ in range(n - 2):
        a, b = b, a + b
    return a


def fibo_recursion(n):
    if n < 2:
        return 1
    return fibo_recursion(n - 1) + fibo_recursion(n - 2)