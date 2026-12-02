a = 0
c = list('roygbv')
farm = c * 1000000
input = []
with open("data/02") as file:
    for line in file.readlines():
        input = list(line)

def travel(input):
    a=0
    p=0
    for i in input:
        x = farm.index(i,p+1)
        d = x - p
        a += d
        p = x
    return a

# Part 1
print(travel(input))

# Part 2
# get counts
s = []
k = {k: 0 for k in c}
for i in input:
    k[i] +=1

# handle the r's
i = 0
while i < k['r']:
    s.append('r')
    i += 1

# drop r
cs = c.copy()
cs.pop(c.index('r'))
cs.reverse()

for p in cs:
    i=0
    while i < k[p]:
        s.append(p)
        i += 1

print(travel(s))
