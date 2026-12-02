def travel(program: str) -> int:
    path = "roygbv"
    distances = {}
    for a in path:
        for b in path:
            distance = path.find(b) - path.find(a)
            distances[a, b] = (distance - 1) % len(path) + 1
        total_distance = 0

    total_distance = 0
    current = "r"
    for p in program:
        total_distance += distances[current, p]
        current = p

    return total_distance

def longest(program: str):
    long = "rvbgyo"
    output = ""
    for c in long:
        output += program.count(c) * c
    return output

with open("input") as f:
    program = f.readline().strip()

print("Part 1:", travel(program))
print("Part 2:", travel(longest(program)))
