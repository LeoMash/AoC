import copy
from collections import defaultdict, deque

f = '6.in'
# f = '6_test.in'
D = open(f).read().strip()
R = [line for line in D.splitlines()]

G = defaultdict(set)
for line in R:
    fr, to = line.split('-')
    fr = int(fr)
    to = set(map(int, to.split(',')))
    for toi in to:
        G[fr].add(toi)
    for toi in to:
        G[toi].add(fr)

print(len(G))
# print(G)

GG = copy.deepcopy(G)

while True:
    ulist = []
    for u, v in G.items():
        if len(v) < 4:
            ulist.append(u)

    for u in ulist:
        G.pop(u)
    for _, v in G.items():
        for u in ulist:
            v.discard(u)
    if len(G) == 1:
        break

print(list(G.keys())[0])

G = GG


def dist_all(s):
    q = deque()
    q.append((0, s))
    dist = {}
    while q:
        d, u = q.popleft()
        if u in dist:
            continue
        dist[u] = d
        for v in G[u]:
            q.append((d + 1, v))

    return dist


DIST = {
    u: dist_all(u) for u in G
}

l1 = DIST[1][2026]
l2 = DIST[2][2026]
l3 = DIST[3][2026]
p1 = (47, 30)
p2 = (29, 59)
p3 = (56, 35)


def manhattan_triangulation(beacons):
    u_min, u_max = -float('inf'), float('inf')
    v_min, v_max = -float('inf'), float('inf')

    uv_beacons = []
    for x, y, d in beacons:
        u, v = x + y, x - y
        uv_beacons.append((u, v, d))
        u_min = max(u_min, u - d)
        u_max = min(u_max, u + d)
        v_min = max(v_min, v - d)
        v_max = min(v_max, v + d)

    if u_min > u_max or v_min > v_max:
        return []

    u_candidates = {u_min, u_max}
    v_candidates = {v_min, v_max}

    valid_points = set()
    for u in u_candidates:
        for v in v_candidates:
            eq = [max(abs(u - bu), abs(v - bv)) == bd for bu, bv, bd in uv_beacons]
            if all(eq):
                x = (u + v) / 2
                y = (u - v) / 2
                valid_points.add((int(x), int(y)))

    return list(valid_points)


beacons = [(*p1, l1), (*p2, l2), (*p3, l3)]
qqq = manhattan_triangulation(beacons)
print(qqq)

candidates = sorted(G.keys())[3:]
print(candidates)

for v in candidates:
    l1 = DIST[1][v]
    l2 = DIST[2][v]
    l3 = DIST[3][v]
    beacons_temp = ((*p1, l1), (*p2, l2), (*p3, l3))
    qqq = manhattan_triangulation(beacons_temp)
    if len(qqq) == 1:
        print(v, qqq)
        p4 = qqq[0]
        l4 = DIST[v][2026]
        beacons.append((*p4, l4))

print(beacons)
qqq = manhattan_triangulation(beacons)
print(qqq)
assert len(qqq) == 1
print(f"{qqq[0][0]},{qqq[0][1]}")
