import sys

input = sys.stdin.readline

N, P = map(int, input().split())

visited = {}


def calc(num, cnt):
    if num in visited:
        return cnt - visited[num]
    else:
        visited[num] = cnt

    cnt = calc(num * N % P, cnt + 1)
    return cnt


print(calc(N, 1))
