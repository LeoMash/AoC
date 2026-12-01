f = '1.in'
# f = '1_test.in'
D = open(f).read().strip()
R = [int(line) for line in D.splitlines()]

from collections import Counter
import math

c = Counter(R).most_common()

most3 = [x for x, _ in c[:3]]
least3 = [x for x, _ in c[-3:]]

print(math.prod(most3))
print(math.prod(least3))
