"""

loop ->
current position x, y
current direction dx, dy
update next position
check next position is valid or not

update position and direction

<- end loop

"""

import sys

input = sys.stdin.readline

N, k = map(int, input().split())

mat = []
for _ in range(N):
    mat.append(list(map(int, input().split())))

dxdys = {
    0: ((1, 0), (0, 1)),
    1: ((1, 0), (0, -1)),
    2: ((-1, 0), (0, 1)),
    3: ((-1, 0), (0, -1)),
    4: ((-1, 0), (1, 0)),
    5: ((0, -1), (0, 1)),
}


def solve():
    # initialization
    x, y, dx, dy = 0, -1, 0, 1

    cnt = 0
    while 1:
        nx, ny = x + dx, y + dy

        if nx == N - 1 and ny == N:
            return cnt

        if nx < 0 or nx >= N or ny < 0 or ny >= N:
            return -1

        dx1, dy1 = dxdys[mat[nx][ny]][0]
        dx2, dy2 = dxdys[mat[nx][ny]][1]
        if dx1 + nx == x and dy1 + ny == y:
            dx, dy = dx2, dy2
        elif dx2 + nx == x and dy2 + ny == y:
            dx, dy = dx1, dy1
        else:
            return -1

        x, y = nx, ny
        cnt += 1

    return cnt


def solve_with_k():
    if k == 0:
        return solve()

    cnts = []
    for i in range(N):
        for j in range(N):
            elem = mat[i][j]
            for l in range(6):
                if elem != l:
                    mat[i][j] = l
                    cnt = solve()
                    if cnt != -1:
                        cnts.append(cnt)

            mat[i][j] = elem

    if cnts:
        return min(cnts)
    else:
        return -1


print(solve_with_k())
