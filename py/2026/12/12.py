import heapq
import re
from typing import Deque

f = '12.in'
# f = '12_test.in'
D = open(f).read().strip()
ROOMS = D.split('\n\n\n')

RE_NAME = re.compile(r"^Room \"(\w+)\":")

R = {}
N = 0
for room in ROOMS:
    line_name, recoursive, mundane = room.split('\n\n')
    m = RE_NAME.match(line_name)
    assert m is not None
    name = m.group(1)
    recoursive = [row for row in recoursive.splitlines()]
    N = len(recoursive)
    mundane = [row for row in mundane.splitlines()]
    assert N == len(mundane)
    R[name] = (recoursive, mundane)

print(N)
MID = N // 2
print(R)

DIR4 = [
    (-1, 0),
    (0, 1),
    (1, 0),
    (0, -1),
]
DOORS = [(0, MID), (MID, N - 1), (N - 1, MID), (MID, 0)]
INF = float('inf')

def base(g):

    paths = [[INF for _ in range(4)] for _ in range(4)]
    for fr in range(4):
        sx, sy = DOORS[fr]
        if g[sx][sy] != '.':
            continue

        dist = {}

        q = Deque()
        q.append((sx, sy, 0))
        while q:
            x, y, d = q.popleft()
            dist[(x,y)] = d

            for dx, dy in DIR4:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < N and 0 <= ny < N):
                    continue
                if g[nx][ny] != '.':
                    continue
                if (nx, ny) in dist:
                    continue
                q.append((nx, ny, d + 1))

        for to in range(4):
            d = dist.get(DOORS[to], INF)
            paths[fr][to] = d

    return paths

cur = {}
for room, (_, mun) in R.items():
    cur[room] = base(mun)


def build(rec, prev):
    V = N * N * 4
    adj = [[] for _ in range(V)]
    for x in range(N):
        for y in range(N):
            c = rec[x][y]
            paths = prev[c]
            base_idx = (x * N + y) * 4

            for a in range(4):
                for b in range(4):
                    if a == b or paths[a][b] == INF:
                        continue
                    adj[base_idx + a].append((base_idx + b, paths[a][b]))

    def add_edge(u, v):
        adj[u].append((v, 1))
        adj[v].append((u, 1))

    v_idx = lambda r, c, s: (r * N + c) * 4 + s

    for x in range(N):
        for y in range(N):
            if y + 1 < N:
                add_edge(v_idx(x, y, 1), v_idx(x, y + 1, 3))
            if x + 1 < N:
                add_edge(v_idx(x, y, 2), v_idx(x + 1, y, 0))

    paths = [[INF for _ in range(4)] for _ in range(4)]

    out_doors = [
        v_idx(*DOORS[i], i) for i in range(4)
    ]
    for fr in range(4):
        pq = []
        heapq.heappush(pq, (0, out_doors[fr]))
        dist = {out_doors[fr]: 0}
        while pq:
            du, u = heapq.heappop(pq)
            if du > dist[u]:
                continue

            for v, dv in adj[u]:
                nd = du + dv
                d = dist.get(v, INF)
                if nd < d:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        for to in range(4):
            paths[fr][to] = dist.get(out_doors[to], INF)

    return paths

print(cur)
for rec_step in range(9):
    nxt = {}
    for room, (rec, _) in R.items():
        nxt[room] = build(rec, cur)
    cur = nxt
    print(cur)

print(cur['T'][3][1])