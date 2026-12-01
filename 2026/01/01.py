from collections import defaultdict

numbers = defaultdict(int)

with open("input") as f:
    for line in f.readlines():
        numbers[int(line)] += 1

counts = sorted(
    numbers.items(),
    key=lambda t: t[1],
    reverse=True,
)

a, b, c = (n for n, _ in counts[:3])
print("Part 1:", a * b * c)

a, b, c = (n for n, _ in counts[-3:])
print("Part 2:", a * b * c)

