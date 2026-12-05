def is_valid_sequence(barcode: str, s: int) -> bool:
    pattern: dict[int, str | None] = {n: None for n in range(s)}
    for i, color in enumerate(barcode):
        if color == "?":
            continue
        slot = i % s
        if pattern[slot] is None:
            pattern[slot] = color
        elif pattern[slot] != color:
            return False
    return True


def shortest_instruction(barcode: str) -> int:
    for s in range(1, len(barcode) + 1):
        if is_valid_sequence(barcode, s):
            return s
    return 0


instructions = 0
barcode = ""
with open("input") as f:
    for line in f.readlines():
        line = line.strip()
        barcode += line
        instructions += shortest_instruction(line)


print("Part 1:", instructions)
print("Part 2:", shortest_instruction(barcode))
