import os
line,*rows = open('/input/'+os.listdir('/input')[0])
for start in range(0, int(line.split()[-1])): rows = list("".join(f"...#{count}....."[sum(row.count('#', value - bool(value), value + 2) for row in rows[number - bool(number): number + 2])] for value, count in enumerate(line.split()[-1])) + '\n'
    for number, line in enumerate(rows))
open('/output/'+os.listdir('/input')[0][: - 2] + 'out','w').write("".join(rows))