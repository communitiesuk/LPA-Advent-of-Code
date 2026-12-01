from math import prod

with open('input_jac.txt') as f:
    data = [int(d.strip()) for d in f.readlines()]
    
counts = {}
for d in data:
    if d in counts:
        counts[d] += 1
    else:
        counts[d] = 1
        
pt1 = prod([i[0] for i in sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3]])
pt2 = prod([i[0] for i in sorted(counts.items(), key=lambda x: x[1])[:3]])

print(pt1)
print(pt2)



