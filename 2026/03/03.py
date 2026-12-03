from itertools import combinations

type Grid = set[tuple[int, int]]
grid: Grid = set()

m_x = m_y = 0
with open("input") as f:
    for y, line in enumerate(f.readlines()):
        m_y = max(m_y, y)
        line = line.strip()
        for x, c in enumerate(line):
            m_x = max(m_x, x)
            if c == "#":
                grid.add((x, y))

def one(grid: Grid) -> int:
    count = 0

    for x, y in grid:
        d = 1
        c_x, c_y = x, y
        # Traverse the diagonal until we're out of bounds
        while c_x < m_x and c_y < m_y:
            c_x = x + d
            c_y = y + d
            if (c_x, c_y) in grid and (c_x, y) in grid and (x, c_y) in grid:
                count += 1

            d += 1
    return count

def two(grid: Grid) -> int:
    # The formula below to get one coordinate of a "side point"
    # actually contains a divide by 2 at the end. I also used
    # to have a separate check to avoid fractional points.
    # 
    # Comparing the "undivided" points against a doubled grid
    # fixes both of those problems
    doubled_grid = {(2 * x, 2 * y) for x, y in grid}
    count = 0

    for (x1, y1), (x2, y2) in combinations(grid, 2):
        # Check both "side points" (at double scale)
        a = x1 + x2 - (y2 - y1), y1 + y2 + (x2 - x1)
        if a not in doubled_grid:
            continue

        b = x1 + x2 + (y2 - y1), y1 + y2 - (x2 - x1)
        if b in doubled_grid:
            count += 1

    return count // 2

print("Part 1:", one(grid))
print("Part 2:", two(grid))
