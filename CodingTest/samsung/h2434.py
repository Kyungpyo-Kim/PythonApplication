# from collections import defaultdict
# from typing import List

# n = None
# plane = None
# pieces = None
# pieces_cnt = None


# def init(N: int, mPlane: List[List[int]]) -> None:
#     global n, plane, pieces_cnt, pieces
#     n = N
#     plane = mPlane

#     pieces = []
#     pieces_cnt = defaultdict(int)

#     plane_cum_r = [[0] * (n + 1) for _ in range(n + 1)]
#     plane_cum_c = [[0] * (n + 1) for _ in range(n + 1)]
#     for i in range(n):
#         plane_cum_r[i][0] = plane[i][0]
#         plane_cum_c[0][i] = plane[0][i]

#     for i in range(n):
#         for j in range(n):
#             plane_cum_r[i][j + 1] = plane[i][j + 1] + plane_cum_r[i][j]
#             plane_cum_c[j + 1][i] = plane[j + 1][i] + plane_cum_c[j][i]

#     for r in range(n - 5):
#         for c in range(n - 5):
#             if (
#                 plane_cum_r[r + 5][c] - plane_cum_r[r + 5][c] > 0
#                 and plane_cum_r[r + 5][c + 4] - plane_cum_r[r + 5][c + 4] > 0
#                 and plane_cum_c[r][c + 5] - plane_cum_c[r][c] > 0
#                 and plane_cum_c[r + 4][c + 5] - plane_cum_c[r + 4][c] > 0
#             ):
#                 if (
#                     sum(
#                         plane_cum_r[r + 5][c + i] - plane_cum_r[r + 5][c + i]
#                         for i in range(5)
#                     )
#                     == 7
#                 ):
#                     pieces.append((r, c))

#                     p = []
#                     for i in range(5):
#                         for j in range(5):
#                             p.append(plane[r + i][c + j])

#                     pieces_cnt[tuple(p)] += 1

#     print(f"{len(pieces)=}")


# def getCount(mPiece: List[List[int]]) -> int:
#     ans = 0
#     for i in range(4):  # 0, 90, 180, 270
#         mPiece = [list(reversed(col)) for col in zip(*mPiece)]
#         p = []
#         for i in range(5):
#             for j in range(5):
#                 p.append(plane[i][j])
#         ans += pieces_cnt[tuple(p)]
#     return ans


# def getPosition(mRow: int, mCol: int) -> int:
#     if len(pieces) == 0:
#         return 0

#     for r, c in pieces:
#         if r <= mRow < r + 5 and c <= mCol < c + 5:
#             break

#     p = []
#     for i in range(5):
#         for j in range(5):
#             p.append(plane[r + i][c + j])

#     for rr, cc in pieces:
#         if rr == r and cc == c:
#             continue

#         pp = []
#         for i in range(5):
#             for j in range(5):
#                 pp.append(plane[rr + i][cc + j])

#         pp = []
#         for i in range(5):
#             for j in range(5):
#                 pp.append(plane[rr + i][cc + j])

#         pp = []
#         for i in range(5):
#             for j in range(5):
#                 pp.append(plane[rr + i][cc + j])

#         pp = []
#         for i in range(5):
#             for j in range(5):
#                 pp.append(plane[rr + i][cc + j])

#     return 0

from typing import List

hashes = {}
plane_hash = []


def checkexist(mplane, row, col):
    edges = [0] * 4
    for i in range(5):
        if (
            mplane[row][col + i]
            + mplane[row + i][col]
            + mplane[row + i][col + 4]
            + mplane[row + 4][col + i]
            > 20
        ):
            return 0
        edges[0] += mplane[row][col + i]
        edges[1] += mplane[row + i][col]
        edges[2] += mplane[row + i][col + 4]
        edges[3] += mplane[row + 4][col + i]

    if not all(edges):
        return 0

    hashes_d = [0] * 4
    pos = -1
    cnt = 0
    for i in range(5):
        for j in range(5):
            cnt += mplane[row + i][col + j]
            pos += 1
            hashes_d[0] += mplane[row + i][col + j] << pos
            hashes_d[1] += mplane[row + j][col + 4 - i] << pos
            hashes_d[2] += mplane[row + 4 - i][col + 4 - j] << pos
            hashes_d[3] += mplane[row + 4 - j][col + i] << pos

    if cnt == 7:
        return min(hashes_d)
    return 0


def init(N: int, mPlane: List[List[int]]) -> None:
    global hashes, plane_hash
    hashes = {}
    plane_hash = [[0] * N for _ in range(N)]

    for row in range(N - 4):
        for col in range(N - 4):
            hash = checkexist(mPlane, row, col)
            if hash:
                if hash in hashes:
                    hashes[hash][0] += 1
                else:
                    hashes[hash] = [1, (row + 2) * 10000 + col + 2]
                for i in range(5):
                    for j in range(5):
                        plane_hash[i + row][j + col] = hash


def getCount(mPiece: List[List[int]]) -> int:
    hashes_d = [0] * 4
    pos = -1
    for i in range(5):
        for j in range(5):
            pos += 1
            hashes_d[0] += mPiece[i][j] << pos
            hashes_d[1] += mPiece[j][4 - i] << pos
            hashes_d[2] += mPiece[4 - i][4 - j] << pos
            hashes_d[3] += mPiece[4 - j][i] << pos

    hash = min(hashes_d)
    if hash in hashes:
        return hashes[hash][0]
    return 0


def getPosition(mRow: int, mCol: int) -> int:
    return hashes[plane_hash[mRow][mCol]][1]


# import sys

# from solution import getCount, getPosition, init

CMD_INIT = 0
CMD_CNT = 1
CMD_POSITION = 2

MAX_SIZE = 1000

Map = [[0 for _ in range(MAX_SIZE)] for _ in range(MAX_SIZE)]
Piece = [[0 for _ in range(5)] for _ in range(5)]
Data = [0 for _ in range(40000)]


def init_map(N: int):
    global Map, Data
    idx = 0
    x = 0
    for i in range(int(N / 25)):
        for y in range(N):
            data = Data[idx]
            idx = idx + 1
            bit = 1
            for m in range(25):
                if data & bit != 0:
                    Map[y][x + m] = 1
                else:
                    Map[y][x + m] = 0
                bit = bit * 2
        x = x + 25

    dcnt = N % 25
    if dcnt != 0:
        for y in range(N):
            data = Data[idx]
            idx = idx + 1
            bit = 1
            for m in range(dcnt):
                if data & bit != 0:
                    Map[y][x + m] = 1
                else:
                    Map[y][x + m] = 0
                bit = bit * 2


def make_piece(data: int):
    global Piece
    bit = 1
    for i in range(5):
        for k in range(5):
            if data & bit != 0:
                Piece[i][k] = 1
            else:
                Piece[i][k] = 0
            bit = bit * 2


def run():
    global Map, Data, Piece
    input_iter = iter(input().split())
    Q = int(next(input_iter))
    okay = False

    for q in range(Q):
        input_iter = iter(input().split())
        cmd = int(next(input_iter))
        if cmd == CMD_INIT:
            N = int(next(input_iter))
            cnt = int(next(input_iter))
            for i in range(0, cnt):
                input_iter = iter(input().split())
                Data[i] = int(next(input_iter))
            init_map(N)
            init(N, Map)
            okay = True
        elif cmd == CMD_CNT:
            Data[0] = int(next(input_iter))
            make_piece(Data[0])
            ans = int(next(input_iter))
            ret = getCount(Piece)
            if ret != ans:
                okay = False
        elif cmd == CMD_POSITION:
            row = int(next(input_iter))
            col = int(next(input_iter))
            ret = getPosition(row, col)
            ans = int(next(input_iter))
            if ret != ans:
                okay = False
        else:
            okay = False
    return okay


import cProfile
import pstats

profile = cProfile.Profile()
profile.enable()

if __name__ == "__main__":
    # sys.stdin = open('sample_input.txt', 'r')
    T, MARK = map(int, input().split())

    # T = 1

    for tc in range(1, T + 1):
        score = MARK if run() else 0
        print("#%d %d" % (tc, score), flush=True)

profile.disable()

stats = pstats.Stats(profile).strip_dirs().sort_stats(pstats.SortKey.TIME)
stats.print_stats()
