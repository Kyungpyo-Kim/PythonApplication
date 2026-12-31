import sys

input = sys.stdin.readline

n = int(input())


def factorial(n, res):
    if n == 1:
        print(f"{n}! = {n}")
        return res
    else:
        print(f"{n}! = {n} * {n-1}!")
        res = n * factorial(n - 1, res)
    return res


print(factorial(n, 1))
