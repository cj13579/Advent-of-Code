a=0
b=0
input = []
with open("data/05") as file:
    for line in file.readlines():
        input.append(line.strip())

from itertools import product as choose

import re
buttons = [ button.strip("[]") for button in input[0].split(' ')]

all_presses  = [_ for _ in choose(buttons, repeat=1)]
all_presses += [_ for _ in choose(buttons, repeat=2)]
all_presses += [_ for _ in choose(buttons, repeat=3)]


def calcNumber(c):
    j = 0
    for b in c:
        b = b.replace('[', '').replace(']', '')

        if '*' in b:
            x = b.replace('*', '')
            j = j * int(x)
            continue
        if '/' in b:
            b = b.replace('/', '')
            j = (j // int(b)) # type: ignore
            continue
        if '->' in b:
            m = re.match(r'(\d+)->(\d+)', b)
            if m:
                s1 = m.group(1)
                s2 = m.group(2)
                s = str(j).replace(s1, s2)
                j = int(s)
            continue
        if 'oct' in b: 
            if j == 0: continue
            j = int(oct(j)[2:])
            continue
        if 'bksp' in b:
            x = len(str(j))
            if x == 1: 
                j=0
                j = j
            else:
                j = int(str(j)[:-1])
            continue
        else:
            j = int(str(j) + b)
            continue
    return j

combs = []
for press in all_presses:
    combs.append(calcNumber(press))
distinct_combs = set(combs)
for comb in distinct_combs:
    a += comb
print(a)
