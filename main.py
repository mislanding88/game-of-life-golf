import glob
line, *rows = open(glob.glob('/input/*')[0])
for start in range(0, int(line.split()[-1])): rows = list("".join(f"...#{count}....."[sum(("", *row)[value:][:3].count('#') for row in ("", *rows)[number:][:3])] for value, count in enumerate(line.split()[-1])) + '\n'
    for number, line in enumerate(rows))
open('out'.join(glob.glob('/input/*')[0].split('in')), 'at').write("".join(rows))