with open('input1.txt', 'r') as file:
     lists = [line.strip() for line in file]

diff = 0
an = []
bn = []

for i in lists:
    split = i.split()
    a = split[0]
    b = split[1]
    an.append(a)
    bn.append(b)

x = 0
for i in an:
    for j in range(len(bn)):
        if i == bn[j]:
            x += 1
    diff += x*int(i)
    x = 0

print(diff)

