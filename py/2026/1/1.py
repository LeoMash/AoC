f = '1.in'
# f = '1_test.in'
D = open(f).read().strip()
R = [int(line) for line in D.splitlines()]

from collections import Counter

c = Counter(R).most_common()

ans1 = (c[0][0] * c[1][0] * c[2][0])
print(ans1)

ans2 = (c[-1][0] * c[-2][0] * c[-3][0])
print(ans2)
