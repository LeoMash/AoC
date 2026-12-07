from collections import defaultdict
import re


f = '7.in'
# f = '7_test.in'
D = open(f).read().strip()
R = [line for line in D.splitlines()]


RULES = defaultdict(list)

RULE_TYPE_AT = 0
RULE_TYPE_FROM = 1
RULE_TYPE_BETWEEN = 2


for line in R:
    m = re.match('(^[A-Z]+) is (.*)$', line)
    assert m != None
    name = m.group(1)
    rule = m.group(2)

    r = None
    if 'at' in rule:
        rule = rule[3:]
        coords = rule.split(',')
        r = (RULE_TYPE_AT, int(coords[0]), int(coords[1]))
        RULES[name].append(r)
        continue

    if 'from' in rule:
        rule = rule.split(' from ')
        assert len(rule) == 2
        coords = rule[0].split(',')
        name_from = rule[1]
        r = (RULE_TYPE_FROM, name_from, int(coords[0]), int(coords[1]))
        RULES[name].append(r)
        continue

    assert 'between' in rule
    mm = re.match('between ([A-Z]+) and ([A-Z]+)', rule)
    assert mm != None
    nm1 = mm.group(1)
    nm2 = mm.group(2)
    r = (RULE_TYPE_BETWEEN, nm1, nm2)
    RULES[name].append(r)

import z3

points = {}
for n in RULES:
    points[n] = (z3.Reals(f"{n}_x {n}_y"))

def get_point(name):
    p = points.get(name, None)
    if p is None:
        p = (z3.Reals(f"{name}_x {name}_y"))
        points[name] = p
    return p

s = z3.Solver()
for n, rl in RULES.items():
    for r in rl:
        nx, ny = points[n]
        if r[0] == RULE_TYPE_AT:
            cx, cy = (r[1], r[2])
            s.add(nx == cx)
            s.add(ny == cy)

        if r[0] == RULE_TYPE_FROM:
            relx, rely = get_point(r[1])
            dx, dy = (r[2], r[3])
            s.add(nx == relx + dx)
            s.add(ny == rely + dy)

        if r[0] == RULE_TYPE_BETWEEN:
            c1x,c1y = get_point(r[1])
            c2x,c2y = get_point(r[2])
            s.add(nx * 2 == c1x + c2x)
            s.add(ny * 2 == c1y + c2y)

qqq = s.check()
for ass in s.assertions():
    print(ass)
print(qqq)
assert qqq == z3.sat
m = s.model()
print(f"{m[points["SHOVEL"][0]]},{m[points["SHOVEL"][1]]}")
print(f"{m[points["X"][0]]},{m[points["X"][1]]}")
