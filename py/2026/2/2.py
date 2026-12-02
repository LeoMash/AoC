from collections import Counter
from typing import Optional

f = '2.in'
# f = '2_test.in'
D = open(f).read().strip()

pattern = "roygbv"

IDX = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}
DD = {}
for l in pattern:
    i1 = IDX[l]
    for l2 in pattern:
        i2 = IDX[l2]
        if i2 > i1:
            DD[(l, l2)] = i2 - i1
        else:
            DD[(l, l2)] = i2 - i1 + 6
# print(DD)


def dist(s: str):
    dist = 0
    cur = 'r'
    for c in s:
        dist += DD[(cur, c)]
        cur = c

    return dist


assert dist("obbvb") == 16
assert dist("roygbv") == 11
assert dist("vbgyor") == 30
assert dist("vvvvvv") == 35

print(dist(D))


def rearrange_max(s: str):
    cnt = Counter(s)
    max_pattern = 'rvbgyo'
    new_s = ''.join([c * cnt[c] for c in max_pattern])
    return new_s


def test_rearrange_max(s: str, gold_s: Optional[str], gold_dist: int):
    max_s = rearrange_max(s)
    if gold_s is not None:
        assert max_s == gold_s
    assert dist(max_s) == gold_dist


test_rearrange_max('rybryb', 'rrbbyy', 32)
test_rearrange_max('vrvbvg', 'rvvvbg', 33)
test_rearrange_max('groovyyoyo', None, 55)
test_rearrange_max('roygbvroygbvroygbv', None, 103)

print(dist(rearrange_max(D)))
