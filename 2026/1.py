from collections import Counter
import math

with open("1.input", "r", encoding="utf-8") as file:
    content = file.read()

def p1 (input):
    most_common = Counter(input.split()).most_common(3)
    return math.prod(int(ns) for [ns, count] in most_common)

def p2 (input):
    least_common = Counter(input.split()).most_common()[::-1][0:3]
    return math.prod(int(ns) for [ns, count] in least_common)

print(p1(content), p2(content))
