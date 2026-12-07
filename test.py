import random

basePower = 15

randNum = random.randint(1,8)

hits = 0
if randNum == 1:
    hits = 1
elif randNum == 2:
    hits = 2
elif randNum <= 5:
    hits = 3
else:
    hits = 4
powers = []

for i in range(hits+1):
    powers.append(basePower*(i+1))

powers.pop(0)

print(powers)