import math

f = '8.in'
# f = '8_test.in'
D = open(f).read().strip()
R = [line for line in D.splitlines()]
print(R)
SEED = R[0][6:]
START = int(R[1][16:]) - 1
LEN = int(R[2][17:])
print(SEED, START, LEN)

S = []
S.extend([c for c in SEED])
print(S)

STEP = 1
while True:
    FROM = STEP - 1
    TO = FROM + STEP
    s = S[FROM : TO]
    S.extend(reversed(s))
    print(STEP, ''.join(s), len(S))
    if len(S) >= START + LEN:
        break
    STEP += 1
PASS = S[START:START+LEN]
print(''.join(PASS))

def char_at(idx):
    # print(idx)
    if idx < len(SEED):
        return SEED[idx]

    idx -= len(SEED)

    step = 0
    while step*(step + 1) // 2 <= idx:
        step = step + 1

    offset = idx - (step - 1) * step // 2

    rev_idx = 2 * (step - 1) - offset
    return char_at(rev_idx)

START += 100000000000000
PASS = ''.join([char_at(i) for i in range(START, START + LEN)])
print(PASS)