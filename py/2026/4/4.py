f = '4.in'
# f = '4_test.in'
D = open(f).read().strip()
R = [line for line in D.splitlines()]


def solve(r: str):
    l = len(r)
    # print(f"solve: {r}, len {l}")
    for i in range(1, l + 1):
        # print(f"try: {i}")
        patt = ['?'] * i
        for j in range(l):
            patt_idx = j % i
            if r[j] == '?':
                continue
            if patt[patt_idx] == '?':
                patt[patt_idx] = r[j]
            else:
                if patt[patt_idx] != r[j]:
                    break
        else:
            # print(f"success: {patt}, len {i}")
            return i
        # print(f"fail: {patt}")
        continue

    assert False

ans1 = 0
for r in R:
    ans1 += solve(r)
print(ans1)

rr = ''.join(R)
ans2 = solve(rr)
print(ans2)

