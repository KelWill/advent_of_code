ex = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""


from collections import defaultdict
def main (s):
    g = {}
    for r, line in enumerate(s.splitlines()):
        for c, v in enumerate(line):
            g[r * 1j + c] = v
    directions = [dx + 1j * dy for dx in (1, 0, -1) for dy in (1, 0, -1) if dx or dy]
    p1 = 0
    p2 = 0
    for pos in g.keys():
        if g[pos] != "@":
            continue
        neighbors = [pos + d for d in directions if pos + d in g]
        p1 += len([n for n in neighbors if g[n] == "@"]) < 4

    while True:
        removed_count = 0

        for pos in g:
            if g[pos] != "@":
                continue
            neighbors = [pos + d for d in directions if pos + d in g]
            if len([n for n in neighbors if g[n] == "@"]) < 4:
                removed_count += 1
                g[pos] = "."
        if not removed_count:
            break
        p2 += removed_count

    return p1, p2

print(main(ex))     
print(main(open("day4-input").read()))

