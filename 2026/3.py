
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
        for l in range(1, width - int(tree.imag)):
            if tree + l in trees and tree + l * 1j in trees and tree + l + l * 1j in trees:
                p1 += 1

        for r_corner in trees:
            if r_corner == tree or r_corner.imag <= tree.imag or r_corner.real < tree.real:
                continue
            v1 = r_corner - tree
            v2 = v1.real * 1j + -v1.imag
            v3 = v1 + v2
            if all(tree + v in trees for v in [v1, v2, v3]):
                p2 += 1

    return p1, p2

print(solution(open("3.input").read().strip()))
