import sys

input = sys.stdin.readline

N = int(input())


def stack_star(n, stack, cnt):
    if n == 1:
        stack.append("*")
        cnt += 1
    else:
        s, c = stack_star(n - 1, [], cnt)
        stack += s
        stack.append("*" * n)
        stack += s
        cnt += 2 * c + n

    return stack, cnt


stack, cnt = stack_star(N, [], 0)

for s in stack:
    print(s)
print(cnt)
