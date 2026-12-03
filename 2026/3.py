
def solution (input):
    trees = set()
    for r, row in enumerate(input.split()):
        for c, char in enumerate(row):
            if char != "#":
                continue
            trees.add(r + c * 1j)

    p1, p2 = 0, 0
    width = len(input.split()[0])

    for tree in trees:
        for r_corner in trees:
            if r_corner == tree or r_corner.imag <= tree.imag or r_corner.real < tree.real:
                continue
            v1 = r_corner - tree
            v2 = v1 * -1j
            v3 = v1 + v2
            if all(tree + v in trees for v in [v1, v2, v3]):
                p2 += 1
                p1 += v1.real == 0 # no rotation

    return p1, p2

print(solution(open("3.input").read().strip()))
