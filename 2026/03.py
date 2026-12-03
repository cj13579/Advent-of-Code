a=0
forest = []
with open("data/03") as file:
    for line in file.readlines():
        input = list(line.strip())
        forest.append(input)

def checkSquare(row, col, distance) -> int:
    c = 0
    if row + distance >= len(forest):
        return 0
    bottom = forest[row + distance]
    if bottom[col] == "#":
        c += 1
    if bottom[col+distance] == "#":
        c += 1

    if c == 2:
        return 1
    else:
        return 0

for row in enumerate(forest):
    for col in enumerate(row[1]):
        if col[1] == "#":
            for i in range(col[0] + 1, len(row[1])):
                if row[1][i] == "#":
                    distance = i - col[0]
                    a +=checkSquare(row[0], col[0], distance)

print(a)