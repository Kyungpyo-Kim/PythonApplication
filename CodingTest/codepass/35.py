import sys

input = sys.stdin.readline

N = int(input())

arr = [int(input()) for _ in range(N)]

res = []

visited = [0] * N


def solve(n, ret):
    if visited[n - 1]:
        return ret
    else:
        ret.append(n)
        visited[n - 1] = 1
