import math

with open("input") as f:
    lines = f.readlines()

    _, seed = lines[0].split()

    _, _, start = lines[1].split()
    start = int(start)

    _, _, length = lines[2].split()
    length = int(length)


"""
l_0 = len(seed). Step s (1, 2, 3, ...) appends s chars: s[s-1 : 2s-1] reversed.

Length after s steps (forward):
  l(s) = l_0 + 1 + 2 + ... + s = l_0 + s(s+1)/2
  This is also the 0-based index where the part added by step s+1 starts.

Steps finished before index i (reverse, the inverse of l(s)):
  s(i) = largest s with l(s) <= i
       = floor((sqrt(1 + 8(i - l_0)) - 1) / 2)    (solve l(s) = i with the
                                                   quadratic formula, round down)
  So index i is in the part added by step s(i)+1, which starts at l(s(i)).
"""


def forward(l_0: int, s: int) -> int:
    return l_0 + s * (s + 1) // 2

def reverse(l_0: int, i: int) -> int:
    return math.floor((math.sqrt(1 + (8 * (i - l_0))) - 1) / 2.0)


def char_at(seed: str, index: int) -> str:
    while index >= len(seed):
        root = reverse(len(seed), index)
        forward_root = forward(len(seed), root)
        offset = forward_root - index + root
        index = root + offset
    return seed[index]

def password_at(seed: str, start: int, length: int) -> str:
    password = ""
    for i in range(length):
        password += char_at(seed, start + i - 1)
    return password

print("Part 1:", password_at(seed, start, length))
print("Part 2:", password_at(seed, start + 10**14, length))
