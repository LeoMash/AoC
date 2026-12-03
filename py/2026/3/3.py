f = '3.in'
# f = '3_test.in'
D = open(f).read().strip()
R = [line for line in D.splitlines()]
F = []
for line in R:
    F.append([x for x in line])
N = len(F)
M = len(F[0])
assert N == M
print(F)

ans1 = 0
for sz in range(1, N):
    for i in range(N - sz):
        for j in range(N - sz):
            x1, y1 = i, j
            x2, y2 = i + sz, j
            x3, y3 = i, j + sz
            x4, y4 = i + sz, j + sz
            if F[x1][y1] == '#' and F[x2][y2] == '#' and F[x3][y3] == '#' and F[x4][y4] == '#':
                ans1 += 1
print(ans1)


ans2 = 0
for sz in range(1, N):
    for i in range(N - sz):
        for j in range(N - sz):
            for shift in range(sz):
                x1, y1 = i + shift, j
                x2, y2 = i + sz, j + shift
                x3, y3 = i, j + sz - shift
                x4, y4 = i + sz - shift, j + sz
                if F[x1][y1] == '#' and F[x2][y2] == '#' and F[x3][y3] == '#' and F[x4][y4] == '#':
                    ans2 += 1
print(ans2)