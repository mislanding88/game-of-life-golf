import os
out, = os.listdir('/input')
number, number, number, *rows = open('/input/' + out).read().split()
for row in range(int(number)): rows = [''.join(f"...#{value}....."[sum(row.count('#', key - bool(key), key + 2) for row in rows[number - bool(number): number + 2])] for key, value in enumerate(line)) for number, line in enumerate(rows)]
open('/output/' + out[:-2] + 'out', 'w').write('\n'.join(rows))