

ex = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124"""

def main (s):
    result = 0
    for line in s.split(","):
        start, end = [x for x in map(int, line.split("-"))]
        for n in range(start, end + 1):
            if is_fancy(n):
                result += n
    return result


def is_fancy (n):
    s = str(n)
    for chunk_count in range(2, len(s) + 1):
        if len(s) % chunk_count != 0:
            continue
        size = len(s) // chunk_count
        is_match = True
        for i in range(0, size):
            for chunk in range(1, chunk_count ):
                if s[i] != s[i + chunk * size]:
                    is_match = False
                    break
        if is_match:
            return True
    return False

for number in [824824824, 824824824 - 1]:
    print(number, is_fancy(number))


print(main(ex))
print(main(open("./day2-input").read()))
