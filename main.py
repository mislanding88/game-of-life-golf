import os
s = open('/input/' + os.listdir('/input')[0]).read().split()
R, C, T = map(int, s[:3])
g = [''] + s[3:]
for _ in range(T):
    g[1:] = [''.join('.....###..........'[2 * sum(('.' + r).count('#', x, x + 3) for r in g[y:y + 3]) - (g[y + 1][x] == '#')] for x in range(C)) for y in range(R)]
open('/output/' + os.listdir('/input')[0][:-2] + 'out', 'w').write('\n'.join(g[1:]))
