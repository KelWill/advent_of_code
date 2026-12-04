ex = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
                
def get_instruction_count (line):
    prefix_len = 1
    while True:
        prefix = line[:prefix_len]
        for i, c in enumerate(prefix):
            colors = "roygbv" if c == "?" else c
            did_match_color = False
            for color in colors:
                if all(line[j] == color or line[j] == "?" for j in range(i, len(line), len(prefix))):
                    did_match_color = True
                    break
            if not did_match_color:
                prefix_len += 1
                break
        if did_match_color:
            return len(prefix)


def solution (input):
    p1 = sum(get_instruction_count(line) for line in input.split())
    p2 = get_instruction_count("".join(input.split()))
    return p1, p2
    
real = open("4.input").read().strip()

print(solution(ex))
print(solution(real))
