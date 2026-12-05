import re
from collections import defaultdict

def press (curr, button):
    digits = [*map(int, re.findall(r"\d+", button))]

    if button == "[oct]":
        s = str(oct(curr))
        return int(s[2:])
    if button == "[bksp]":
        return int(str(curr)[:-1] or "0")    
    if button.startswith("[*"):
        return curr * digits[0]
    if button.startswith("[/"):
        return curr // digits[0]
    if "->" in button:
        a, b = digits
        result = ""
        # I wasn't sure if str.replace worked the way it does in JS
        # good to know it doesn't 
        for d in str(curr):
            result += str(b) if d == str(a) else d
        return int(result)
    return int(str(curr) + str(digits[0]))


def solution (buttons):
    cache = {0}
    currs = {0}
    steps = 0
    while currs:
        next_currs = set()
        for curr in currs:
            for button in buttons:
                result = press(curr, button)
                if result > 9999 or result in cache:
                    continue
                cache.add(result)
                next_currs.add(result)
        currs = next_currs
        if steps == 2:
            p1 = sum(n for n in cache)
        steps += 1

    return p1, sum(n for n in cache)

print(solution("[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")))
print(solution(open("./5.input").read().strip().split(" ")))


def press_match (curr, button):
    """
    Based on 4HbQ's solution that uses a trick of turning the button
    into an array so that you can then use the `match` statement
    This feels too clever to me, but I wanted to write it out

    This only works with python 3.10 and above
    """

    match [*button][1:-1]:
        case "o",*_:
            return int(str(oct(curr))[2:])
        case "b",*_:
            return curr // 10 # another 4HbQ trick
        case "*",A:
            return curr * int(A)
        case "/",A:
            return curr // int(A)
        case A,:
            return int(str(curr) + A)
        case A, "-", ">", B:
            return int(str(curr).replace(A, B))
