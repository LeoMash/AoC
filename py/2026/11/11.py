f = '11.in'
# f = '11_test.in'
D = open(f).read().strip()

D_patched = []
for line in D.splitlines():
    if 'if' in line:
        D_patched.append(line + " else acc")
    else:
        D_patched.append(line)

D_patched = '\n'.join(D_patched)

acc = 2026
exec(D_patched)
print(acc)

import re

RE_ADD = re.compile(r"acc = acc \+ (-?\d+)")
RE_SUB = re.compile(r"acc = (-?\d+) - acc")
RE_COND = re.compile(r"if acc ([<>]) (-?\d+)")

intervals = [(2026, 2026)]
for line in reversed(D.splitlines()):
    # print(intervals)
    # print(line)

    cond_m = RE_COND.search(line)
    if cond_m:
        op, limit_val = cond_m.group(1), int(cond_m.group(2))
        action = line.split("if")[0].strip()
    else:
        op, limit_val = None, None
        action = line

    # print(action)
    add = action.startswith('acc = acc')
    if add:
        m = RE_ADD.search(action)
        assert m is not None
        val = int(m.group(1))
    else:
        m = RE_SUB.search(action)
        assert m is not None
        val = int(m.group(1))

    # print(add, val, op, limit_val)
    next_intervals = []
    for l,r in intervals:
        if add:
            prev_l, prev_r = l - val, r - val
        else:
            prev_l, prev_r = val - r, val - l

        if op is None:
            if prev_l <= prev_r:
                next_intervals.append((prev_l, prev_r))
            continue

        assert limit_val is not None
        if op == '<':
            prev_l_cond_true = prev_l
            prev_r_cond_true = min(prev_r, limit_val - 1)
            prev_l_cond_false = max(l, limit_val)
            prev_r_cond_false = r
        elif op == '>':
            prev_l_cond_true = max(prev_l, limit_val + 1)
            prev_r_cond_true = prev_r
            prev_l_cond_false = l
            prev_r_cond_false = min(r, limit_val)
        else:
            assert False

        if prev_l_cond_true <= prev_r_cond_true:
            next_intervals.append((prev_l_cond_true, prev_r_cond_true))
        if prev_l_cond_false <= prev_r_cond_false:
            next_intervals.append((prev_l_cond_false, prev_r_cond_false))

    next_intervals.sort()
    assert next_intervals

    intervals = [next_intervals[0]]
    for l, r in next_intervals:
        last_l, last_r = intervals[-1]
        if l <= last_r + 1:
            intervals[-1] = (last_l, max(last_r, r))
        else:
            intervals.append((l, r))

# print(intervals)

ans2 = 0
for l, r in intervals:
    ans2 += (r - l + 1)
print(ans2)
