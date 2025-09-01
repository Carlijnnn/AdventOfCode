import re

with open('input3.txt', 'r') as file:
     input = file.read().strip()

#print(input)
muls = list(input)
output = 0

def mul(a, b):
    return a * b

a = True    
for i in range(len(muls)):
    x = ''.join(muls[i:i+12])
    y1 = re.match(r'do\(\)', x)
    y2 = re.match(r'don\'t\(\)', x)
    z = re.match(r'mul\(\d{1,3},\d{1,3}\)', x)
    if y1:
        a = True
    if y2:
        a = False
    if z and a:
        match = "res = " + z.group()
        exec(match)
        output += res
            
print(output)