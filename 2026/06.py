a=0
b=0
input = []
with open("data/06") as file:
    for line in file.readlines():
        input.append(line.strip())



lights = {}
for light in input:
    id = light.split('-')[0]
    if id not in lights:
        lights[id] = []
    connections = list(light.split('-')[1].split(','))
    for connection in connections:
        if connection not in lights:
            lights[connection] = []
        lights[id].append(connection)
        lights[connection].append(id)

from collections import deque
outside = deque()
distances = {}

for k,v in lights.items():
    if len(set(v)) < 4:
        outside.append(k)
        distances[k] = 0

while outside:
    k = outside[0]
    outside.popleft()
    for neighbor in lights[k]:
        if neighbor not in distances:
            distances[neighbor] = distances[k] + 1
            outside.append(neighbor)

a = [0,0]
for k,v in distances.items():
    if v > a[1]:
        a[0] = k
        a[1] = v

print(a[0])