import os
number, number, number, *rows = open('/input/'+os.listdir('/input')[0]).read().split()
for start in range(0, int(number)): rows = [''.join(f"...#{count}....."[sum(row.count('#', value - bool(value), value + 2) for row in rows[number - bool(number): number + 2])] for value, count in enumerate(line)) for number, line in enumerate(rows)]
open('/output/'+os.listdir('/input')[0][: - 2] + 'out', 'w').write('\n'.join(rows))