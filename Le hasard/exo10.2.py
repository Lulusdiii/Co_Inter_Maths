from random import random

N = 1000
C = 0

for i in range(1, N + 1):
    x = random()
    y = random()

    if x**2 + y**2 < 1:
        C = C + 1

print(4 * C / N)