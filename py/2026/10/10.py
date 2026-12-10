import heapq
from collections import deque

f = '10.in'
# f = '10_test.in'
D = open(f).read().strip()
D = D.split('\n\n')

R = []
for r in D:
    rows = r.strip().splitlines()
    n = len(rows)
    m = len(rows[0])
    starts = []
    ends = []
    field = []
    for i, row in enumerate(rows):
        field_row = [c for c in row]
        assert len(field_row) == m
        field.append(field_row)
        for j, tile in enumerate(row):
            if tile == '@':
                starts.append((i, j))
            elif tile == 'S':
                ends.append((i, j))
    R.append((field, n, m, starts, ends))

# for field, n, m, starts, ends in R:
#     for row in field:
#         print(row)
#     print(n)
#     print(m)
#     print(starts)
#     print(ends)

def solve(field, n, m, starts, ends):
    for row in field:
        print(row)
    print(n)
    print(m)
    print(starts)
    print(ends)

    def bfs(start):
        q = deque()
        sx, sy = start
        q.append((sx, sy, ''))
        visited = set()

        while q:
            x, y, path = q.popleft()
            visited.add((x,y))

            if field[x][y] == 'S':
                return path
            for dx, dy, d in [(-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')]:
                nx, ny = x + dx, y + dy
                if (nx, ny) not in visited and field[nx][ny] != '#':
                    q.append((nx, ny, path + d))
        assert False

    def a_star_all(starts):

        # helper bfs to fill distances to shelters from every pos
        dist = {pos: 0 for pos in ends}
        q = deque(ends)
        while q:
            pos = q.popleft()
            x, y = pos
            for dx, dy in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                nx, ny = (x + dx, y + dy)
                npos = (nx, ny)
                if npos not in dist and field[nx][ny] != '#':
                    dist[npos] = dist[pos] + 1
                    q.append(npos)

        # print(dist)

        def a_star_score(pos):
            return max(dist[p] for p in pos)

        starts = tuple(starts)
        heap = [(a_star_score(starts), '', starts)]
        best = {starts: 0}

        while heap:
            score, cur_path, pos = heapq.heappop(heap)
            cur_dist = len(cur_path)
            if cur_dist > best[pos]:
                continue

            if all(field[x][y] == 'S' for x, y in pos):
                return cur_path

            for dx, dy, d in [(-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')]:
                npos = []
                for x, y in pos:
                    nx, ny = x + dx, y + dy
                    if field[nx][ny] != '#':
                        npos.append((nx, ny))
                    else:
                        npos.append((x, y))
                npos = tuple(npos)

                if cur_dist + 1 < best.get(npos, float('inf')):
                    best[npos] = cur_dist + 1
                    heapq.heappush(heap, (cur_dist + 1 + a_star_score(npos), cur_path + d, npos))
        assert False


    res = 0
    for start in starts:
        path = bfs(start)
        assert path is not None
        print(start, path, len(path))
        res += len(path)

    path = a_star_all(starts)
    print(path, len(path))
    res2 = len(path)

    return res, res2

ans1 = 1
ans2 = 1
for r in R:
    n, n2 = solve(*r)
    print(n)
    print(n2)
    ans1 *= n
    ans2 *= n2
print(ans1)
print(ans2)
