p1 = 0
p2 = 0
d = {}

with open("data/01") as f:
    data = [line.strip() for line in f.readlines()]

for i in data:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

s = sorted(d.items(),key=lambda item: item[1])[-3:]
for k,v in s:
    if p1 == 0: p1 = int(k)
    else: p1 *= int(k)

print(p1)

# part2
s = sorted(d.items(),key=lambda item: item[1])[:3]
for k,v in s:
    if p2 == 0: p2 = int(k)
    else: p2 *= int(k)
print(p2)