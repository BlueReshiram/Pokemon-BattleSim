import random

def percentChance(percent: int):
    RANGE = 100
    if percent<=0:
        return False
    if percent >= random.randrange(1,(100*RANGE))/RANGE:
        return True
    else:
        return False


averageValTotal = 0
STEPS = 10000
CHANCE = 3
for i in range(STEPS):
    if percentChance(CHANCE):
        averageValTotal += 1.0

print(averageValTotal/STEPS)