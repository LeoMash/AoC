import sys
sys.setrecursionlimit(9999)

f = '5.in'
# f = '5_test.in'
D = open(f).read().strip()
R = [line for line in D.split()]
print(R)

def parse_op(op):
    op = op[1:-1] # strip []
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

# ops_test = [
#     ('add', 9),
#     ('mul', 9),
#     ('div', 2),
#     ('repl', ('1', '9')),
#     ('oct', None),
#     ('bksp', None),
# ]
#
# ops = [
#     ('add', 9),
#     ('repl', ('0', '2')),
#     ('repl', ('1', '9')),
#     ('mul', 7),
#     ('bksp', None),
#     ('div', 2),
#     ('mul', 8),
#     ('add', 4),
#     ('oct', None),
# ]
#
# OPS = ops_test
# OPS = ops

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
        s = str(x)
        s = s[:-1]
        if s == '':
            return 0
        return int(s)
    assert False



vals = dict()
def go(x, n):
    if x in vals and vals[x] <= n:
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

def apply_op2(op, x):
    op_t, op_v = op
    if op_t == 'add':
        new_x = x * 10 + op_v
        if new_x > 9999:
            return x
        return new_x
    if op_t == 'mul':
        new_x = x * op_v
        if new_x > 9999:
            return x
        return new_x
    if op_t == 'div':
        return x // op_v
    if op_t == 'repl':
        s = str(x)
        fr, to = op_v
        s = s.replace(fr, to)
        return int(s)
    if op_t == 'oct':
        octal_str = f"{x:o}"
        new_x = int(octal_str)
        if new_x > 9999:
            return x
        return new_x
    if op_t == 'bksp':
        s = str(x)
        s = s[:-1]
        if s == '':
            return 0
        return int(s)
    assert False

vals = set()
def go2(x):
    if x in vals:
        return
    vals.add(x)

    for op in OPS:
        new_x = apply_op2(op, x)
        # print(x, op, new_x)
        go2(new_x)

go2(0)
print(sorted(vals))
print(sum(vals))