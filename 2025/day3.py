ex = """987654321111111
811111111111119
234234234234278
818181911112111"""


def main (input):
    result = 0
    battery_count = 12
    for line in input.splitlines():
        jolts = ""
        while len(jolts) < battery_count:
            max_i = 0
            for i in range(len(line) - battery_count + len(jolts) + 1):
                if int(line[i]) > int(line[max_i]):
                     max_i = i
            jolts += line[max_i]
            line = line[max_i + 1:]
        result += int(jolts)
    return result
        
            
print(main(ex))
print(main(open("2025/day3-input").read()))
    
