import sys
from collections import defaultdict

from matplotlib import pyplot as plt

sys.setrecursionlimit(100000)

f = '7.in'
# f = '7_test.in'
D = open(f).read().strip()
R = [line for line in D.splitlines()]

import re

RULES = defaultdict(list)

RULE_TYPE_AT = 0
RULE_TYPE_FROM = 1
RULE_TYPE_BETWEEN = 2
RULE_TYPE_LEFT = 4
RULE_TYPE_RIGHT = 5
RULE_TYPE_EQ = 6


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
        r_neg = (RULE_TYPE_FROM, name, -int(coords[0]), -int(coords[1]))
        RULES[name_from].append(r_neg)
        continue

    assert 'between' in rule
    mm = re.match('between ([A-Z]+) and ([A-Z]+)', rule)
    assert mm != None
    nm1 = mm.group(1)
    nm2 = mm.group(2)
    r = (RULE_TYPE_BETWEEN, nm1, nm2)
    RULES[name].append(r)
    rl = (RULE_TYPE_LEFT, name, nm2)
    RULES[nm1].append(rl)
    rr = (RULE_TYPE_RIGHT, nm1, name)
    RULES[nm2].append(rr)

RULES_MAP = defaultdict(set)
for n, rules in RULES.items():
    for rule in rules:
        RULES_MAP[rule].add(n)
for r, nlist in RULES_MAP.items():
    if len(nlist) > 1:
        assert len(nlist) == 2
        print(nlist)
        nm1, nm2 = nlist
        RULES[nm1].append((RULE_TYPE_EQ, nm2))
        RULES[nm2].append((RULE_TYPE_EQ, nm1))

for r in RULES.values():
    r.sort()

assert 'SHOVEL' in RULES

coords = {}
vis = set()
def get_coords(name):
    # print('->', name)
    c = coords.get(name, None)
    if c:
        return c
    if name in vis:
        return None
    vis.add(name)

    for r in RULES[name]:
        if r[0] == RULE_TYPE_AT:
            c = (r[1], r[2])
            coords[name] = c
            return c
        if r[0] == RULE_TYPE_FROM:
            dc = (r[2], r[3])
            relc = get_coords(r[1])
            if relc is None:
                continue
            c = (relc[0] + dc[0], relc[1] + dc[1])
            coords[name] = c
            return c
        if r[0] == RULE_TYPE_BETWEEN:
            c1 = get_coords(r[1])
            if c1 is None:
                continue
            c2 = get_coords(r[2])
            if c2 is None:
                continue
            c = ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)
            coords[name] = c
            return c
        if r[0] == RULE_TYPE_LEFT:
            c1 = get_coords(r[1])
            if c1 is None:
                continue
            c2 = get_coords(r[2])
            if c2 is None:
                continue
            dc = ((c2[0] - c1[0]), (c2[1] - c1[1]))
            c = ((c1[0] - dc[0]), (c1[1] - dc[1]))
            coords[name] = c
            return c
        if r[0] == RULE_TYPE_RIGHT:
            c1 = get_coords(r[1])
            if c1 is None:
                continue
            c2 = get_coords(r[2])
            if c2 is None:
                continue
            dc = ((c2[0] - c1[0]), (c2[1] - c1[1]))
            c = ((c2[0] + dc[0]), (c2[1] + dc[1]))
            coords[name] = c
            return c
        if r[0] == RULE_TYPE_EQ:
            c = get_coords(r[1])
            if c is None:
                continue
            coords[name] = c
            return c
    return None

ans1 = get_coords('SHOVEL')
print(ans1)

for n in RULES:
    print(n, get_coords(n))

uniq_coords = defaultdict(list)
for n, c in coords.items():
    uniq_coords[c].append(n)

for c, nlist in uniq_coords.items():
    if len(nlist) > 1:
        print(c, nlist)

ans2 = get_coords('X')
print(ans2)

def draw():
    import networkx as nx

    g = nx.Graph()
    for u in RULES:
        g.add_node(u)

    for u, rlist in RULES.items():
        for r in rlist:
            print(u, r)
            if r is None:
                continue
            if r[0] == RULE_TYPE_FROM:
                v = r[1]
                g.add_edge(u, v)
                continue
            if r[0] in (RULE_TYPE_BETWEEN, RULE_TYPE_LEFT, RULE_TYPE_RIGHT):
                v1 = r[1]
                v2 = r[2]
                g.add_edge(u, v1)
                g.add_edge(u, v1)
                g.add_edge(u, v2)
                continue

    print(g)
    from networkx.drawing.nx_agraph import graphviz_layout

    plt.figure(figsize=(20, 20), dpi=150)

    pos = graphviz_layout(g, prog="sfdp")

    nx.draw_networkx_edges(g, pos, edge_color="#555555", width=1.0, alpha=0.5)

    node_colors = [
        "#e41a1c" if get_coords(node) else "#1f78b4"
        for node in g.nodes()
    ]
    nx.draw_networkx_nodes(g, pos, node_size=30, node_color=node_colors)
    nx.draw_networkx_labels(g, pos, font_size=8)

    plt.axis("off")

    plt.savefig("large_graph.pdf", bbox_inches="tight")
    plt.show()

# draw()
