from itertools import filterfalse, islice, filterfalse
from functools import reduce
from p1_Haire_Joseph import rnd_gen

# A
def gen_rndtup (m):
    numbers = rnd_gen(1, -1)
    while True:
        x = next(numbers) % m
        y = next(numbers) % m
        yield (min(x, y), max(x, y))


# B
print("Part b: ")
result = islice(filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10)), 8)

# C
print("Part c: ")
a_values = (x % 101 for x in rnd_gen(1, -1))
b_values = (x % 101 for x in rnd_gen(2, -1))
pairs    = ((a, b) for (a, b) in zip(a_values, b_values) if a <= b)
for t in islice(pairs, 8):
    print(t)

# D
print("Part d: ")
numbers   = map(lambda x: x % 101, rnd_gen(1, -1))
divisible = filter(lambda x: x % 13 == 0, numbers)
print(list(islice(divisible, 10)))

# E
print("Part e: ")
good    = filter(lambda t: t[0] + t[1] >= 5, gen_rndtup(10))
first10 = list(islice(good, 10))
sum_a   = reduce(lambda x, y: x + y, map(lambda t: t[0], first10))
sum_b   = reduce(lambda x, y: x + y, map(lambda t: t[1], first10))
print(first10)
print((sum_a, sum_b))