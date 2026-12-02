from collections import Counter

with open("./2.input", "r") as input:
    content = input.read().strip()

def p1 (input):
    curr = 0
    pattern = "roygbv"
    for c in input:
        while True:
            curr += 1
            if pattern[curr % len(pattern)] == c:
                break
    return curr

def p2 (input):
    counts = Counter(input)
    transitions_between_colors = (len(counts) - 1) * 5 - (6 - len(counts))
    initial_r = 6
    return sum((counts[k] - 1) * 6 for k in counts) + transitions_between_colors + initial_r


print(p1(content), p2(content))
