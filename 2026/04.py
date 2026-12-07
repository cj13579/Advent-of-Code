a=0
b=0
input = []
with open("data/04") as file:
    for line in file.readlines():
        input.append(line.strip())

def getInstructions(barcode):

    for i in range(len(barcode)):
        prefix = list(barcode[:i+1])
        suffix = list(barcode[i+1:])

        for idx, s_code in enumerate(suffix):
            p_code = prefix[idx%len(prefix)]
            if s_code == "?":
                continue
            if p_code == "?":
                prefix[idx%len(prefix)] = s_code
                continue
            if p_code == s_code:
                continue
            break
        else:
            return len(prefix)

    
    return len(barcode)

for item in input:
   a += getInstructions(item)
print(a)

b = getInstructions(''.join(input))
print(b)