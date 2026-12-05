import itertools
from typing import Callable

type Button = Callable[[int], int]

def to_oct(v: int) -> int:
    return int(oct(v)[2:])

def backspace(v: int) -> int:
    return v // 10

def replace(a: str, b: str) -> Button:
    def f(v: int) -> int:
        return int(str(v).replace(a, b))
    return f

def multiply(n: int) -> Button:
    def f(v: int) -> int:
        return v * n
    return f

def divide(n: int) -> Button:
    def f(v: int) -> int:
        return v // n
    return f

def append_digit(d: int) -> Button:
    def f(v: int) -> int:
        return v * 10 + d
    return f

def parse(file: str) -> list[Button]:
    buttons: list[Button] = []
    with open(file) as f:
        line = f.readline().strip()
        parts = line.split()
        for p in parts:
            c = p[1:-1]

            if c == "oct":
                buttons.append(to_oct)
            elif c == "bksp":
                buttons.append(backspace)
            elif "->" in c:
                a, b = c.split("->")
                buttons.append(replace(a, b))
            elif c[0] == "*":
                buttons.append(multiply(int(c[1:])))
            elif c[0] == "/":
                buttons.append(divide(int(c[1:])))
            else:
                buttons.append(append_digit(int(c)))
    return buttons

def one(buttons: list[Button]) -> int:
    seen = {0}
    for a, b, c in itertools.product(buttons, repeat=3):
        v = a(0)
        seen.add(v)
        v = b(v)
        seen.add(v)
        v = c(v)
        seen.add(v)
    return sum(seen)

def two(buttons: list[Button]) -> int:
    seen = {0}
    horizon = {0}

    while horizon:
        new_horizon = set()
        for h in horizon:
            for b in buttons:
                v = b(h)

                if v > 9999:
                    continue
                if v in seen:
                    continue

                new_horizon.add(v)
                seen.add(v)
        horizon = new_horizon
    return sum(seen)

buttons = parse("input")

print("Part 1:", one(buttons))
print("Part 2:", two(buttons))
