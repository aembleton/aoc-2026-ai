#!/usr/bin/env python3
def solve(program):
    """Compute total distance traveled by the robot given its program."""
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    idx_of = {c: i for i, c in enumerate(colors)}
    total = 0
    pos = 0  # index in the infinite periodic sequence starting at red
    for ch in program:
        target = idx_of[ch]
        cur = pos % 6
        dist = (target - cur) % 6
        if dist == 0:
            dist = 6
        total += dist
        pos += dist
    return total


def main():
    with open('input.txt', 'r') as f:
        program = f.read().strip()
    answer = solve(program)
    print(answer)


if __name__ == '__main__':
    main()