ex = """3-5
10-14
16-20
12-18

1
5
8
11
17
32"""

def main (s):
    rangestr, ingredientstr = s.split("\n\n")

    p1 = 0

    ranges = []
    rs = []
    for s in rangestr.splitlines():
        start, end = s.split("-")
        ranges.append(range(int(start), int(end) + 1))
        rs.append((int(start), int(end)))
    for n in map(int, ingredientstr.splitlines()):
        p1 += any(n in r for r in ranges)

    results = []
    rs.sort()
    start, end = rs.pop()
    while rs:
        changed = False
        for i, entry in enumerate(rs):
            a, b = entry
            if a <= start and b >= end:
                rs.pop(i)
                start = a
                end = b
                changed = True
                break
            if a >= start and b <= end:
                rs.pop(i)
                changed = True
                break   
            if a < start and b >= start:
                start = a
                rs.pop(i)
                changed = True
                break
            if a <= end and b > end:
                end = b
                rs.pop(i)
                changed = True
                break
        if not changed:
            results.append((start, end))
            start, end = rs.pop()
    results.append((start, end))
    p2 = sum(end - start + 1 for start, end in results)

    return p1, p2

print(main(ex), main(open("./day5-input").read()))
    
    

