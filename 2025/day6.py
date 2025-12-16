

ex = """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  """

from collections import defaultdict

def main (s):
    lines = [line.split() for line in s.splitlines()]
    ops = lines.pop()

    ops = {}
    g = {}
    nums = defaultdict(str)
    for r, row in enumerate(s.splitlines()):
        for c, v in enumerate(row):
            g[r * 1j + c] = v
            if v.isdigit():
                nums[int(c)] += v
            elif v != " ":
                ops[int(c)] = v

    p2 = 0
    seen = set()
    print(ops)
    for k in ops:
        op = ops[k]
        if k in seen:
            continue
        ns = []
        while k - 1 in nums:
            k -= 1

        while k in nums:
            ns.append(int(nums[k]))
            seen.add(k)
            k += 1

        print(op,k,  ns)

        if op == "+":
            p2 += sum(ns)
        else:
            prod = 1
            for n in ns:
                prod *= n
            p2 += prod
        

    return p2
        
        
        

    cols = [list(x) for x in zip(*[line.split() for line in s.splitlines()])]
    for col in cols:
        col.pop() # ops
        row = []
        for i in range(max(len(c) for c in col)):
            s = ""
            for c in col:
                if i < len(c):
                    s += c[i]
            row.append(int(s))
        nums.append(row)

    p2 = 0

    for op, ns in zip(ops, nums):
        print(op, ns)
        if op == "+":
            p2 += sum(ns)
        else:
            prod = 1
            for n in ns:
                prod *= n
            p2 += prod
    return p2

    
                    

    p1 = 0
    for i in range(len(line_num[0])):
        op = ops[i]
        if op == "*":
            prod = 1
            for row in line_num:
                prod *= row[i]
            p1 += prod
        else:
            p1 += sum(row[i] for row in line_num)

    return p1

print(main(ex), main( open("day6-input").read()))
              
        
    
