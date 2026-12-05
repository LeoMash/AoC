import sys

sys.setrecursionlimit(9999)

f = '5.in'
# f = '5_test.in'
D = open(f).read().strip()
R = [line for line in D.split()]
print(R)


def parse_op(op):
    op = op[1:-1]  # strip []
    if op == 'oct':
        return ('oct', None)
    if op == 'bksp':
        return ('bksp', None)
    if op[0] == '/':
        return ('div', int(op[1:]))
    if op[0] == '*':
        return ('mul', int(op[1:]))
    if '->' in op:
        fr, to = op.split('->')
        return ('repl', (fr, to))
    return ('add', int(op))


OPS = []
for op in R:
    OPS.append(parse_op(op))
print(OPS)


def apply_op(op, x):
    op_t, op_v = op
    if op_t == 'add':
        return x * 10 + op_v
    if op_t == 'mul':
        return x * op_v
    if op_t == 'div':
        return x // op_v
    if op_t == 'repl':
        s = str(x)
        fr, to = op_v
        s = s.replace(fr, to)
        return int(s)
    if op_t == 'oct':
        octal_str = f"{x:o}"
        return int(octal_str)
    if op_t == 'bksp':
        return x // 10
    assert False


vals = dict()


def go(x, n):
    if vals.get(x, 999) <= n:
        return
    vals[x] = n
    if n == 3:
        return

    for op in OPS:
        new_x = apply_op(op, x)
        # print(n, x, op, new_x)
        go(new_x, n + 1)


go(0, 0)
print(sorted(vals))
print(sum(vals))

vals = set()


def go2(x):
    if x in vals:
        return
    vals.add(x)

    for op in OPS:
        new_x = apply_op(op, x)
        if new_x > 9999:
            continue
        # print(x, op, new_x)
        go2(new_x)


go2(0)
print(sorted(vals))
print(sum(vals))
