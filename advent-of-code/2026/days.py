from collections import Counter
from pathlib import Path


class InputData:
    def __init__(self, prefix):
        self.sample = Path(f"inputs/{prefix}sample.txt").read_text().strip()
        self.input = Path(f"inputs/{prefix}input.txt").read_text().strip()

        self.sample_lines = self.sample.splitlines()
        self.input_lines = self.input.splitlines()


class CharGrid:
    def __init__(self, text):
        self.text = text

        self.tiles = {}

        lines = text.splitlines()

        self.max_y = len(lines)
        self.max_x = len(lines[0])

        for y, row in enumerate(lines):
            for x, value in enumerate(row):
                self.tiles[(x, y)] = value

    def value_at(self, x, y):
        try:
            return self.tiles[(x, y)]
        except KeyError:
            return None


def day1():
    data = InputData("d1")

    def _solve(lines):
        counts = Counter(lines)
        result = 1

        for value, _ in counts.most_common(3):
            result *= int(value)

        print(result)

    def _solve_least_common(lines):
        counts = Counter(lines)
        result = 1

        for value, _ in counts.most_common()[:-3-1:-1]:
            result *= int(value)

        print(result)
    
    print("day 1a:")
    _solve(data.sample_lines)
    _solve(data.input_lines)

    print("day 1b:")
    _solve_least_common(data.sample_lines)
    _solve_least_common(data.input_lines)


def day2():
    field = "roygbv"
    table = {}

    for i, start in enumerate(field):
        for j, end in enumerate(field):
            if start == end:
                table[start+end] = 6
            else:
                distance = j - i
                if distance < 0:
                    distance = 6 + j - i

                table[start+end] = distance

    print(table)

    data = InputData("d2")
    data.sample = data.sample.strip()

    def _solve(program):
        current = "r"
        steps = 0
        for next in program:
            steps += table[current+next]
            current = next

        return steps

    def _rearrange(program):
        # r -> v -> b -> g -> y -> o
        new = ""

        counts = Counter(program)

        for letter in "rvbgyo":
            new += letter * counts[letter]

        print(f"rearranged: {program} to {new}")
        return new

    print("day 2a:")
    print(_solve(data.sample))
    print(_solve(data.input))

    print("day 2b:")
    print(_solve(_rearrange(data.sample)))
    print(_solve(_rearrange(data.input)))


def day3():
    data = InputData("d3")

    def _solve(text):
        grid = CharGrid(text)
        squares = 0

        current_x = 0
        current_y = 0

        for (x, y), value in grid.tiles.items():
            if value != "#":
                continue

            for size in range(1, grid.max_y):
                tr = grid.value_at(x + size, y)
                br = grid.value_at(x + size, y + size)
                bl = grid.value_at(x, y + size)

                if tr == "#" and br == "#" and bl == "#":
                    squares += 1

        return squares

    def _plus_rotations(text):


        grid = CharGrid(text)
        squares = 0

        current_x = 0
        current_y = 0

        for (x, y), value in grid.tiles.items():
            if value != "#":
                continue

            for size in range(2, grid.max_y):
                for angle in range(1, size):

                    da = angle
                    db = size - angle

                    cx = x + da
                    cy = y + db

                    tr = grid.value_at(cx, cy)

                    cx -= db
                    cy += da

                    br = grid.value_at(cx, cy)

                    cx -= da
                    cy -= db

                    bl = grid.value_at(cx, cy)

                    if tr == "#" and br == "#" and bl == "#":
                        squares += 1

        return squares + _solve(text)

    print("day 3a:")
    print(_solve(data.sample))
    print(_solve(data.input))

    print("day 3b:")
    print(_plus_rotations(data.sample))
    print(_plus_rotations(data.input))


def day4():
    data = InputData("d4")

    def _wildcard_expand(pattern, line):

        pattern = list(pattern)
        line = list(line)

        plen = len(pattern)
        question= "?"

        for i, ch in enumerate(line):
            pattern_ch = pattern[i % plen]

            if pattern_ch == question:
                if ch != question:
                    pattern[i % plen] = ch


        flat = "".join(pattern) * (len(line) // len(pattern) + 1)
        return flat


    def _wildcard_match(size, expanded, line):
        resolved = list(line)

        for i, ch in enumerate(line):
            if ch == "?":
                resolved[i] = expanded[i % size]

        resolved = "".join(resolved)

        return expanded.startswith(resolved)

    def _barcode(line):
        options = list("roygbv")
        pattern = []
        searching = True

        for ch in line:
            pattern.append(ch)

            expanded = _wildcard_expand(pattern, line)
            if _wildcard_match(len(pattern), expanded, line):
                return len(pattern)

        return len(line)


    def _solve(lines):
        instructions = 0

        for line in lines:
            print(line)
            instructions += _barcode(line)

        return instructions

    print("part 4a:")
    print(_solve(data.sample_lines))
    print(_solve(data.input_lines))

    print("part 4b:")
    sample = "".join(data.sample_lines)
    print(_solve([sample]))
    input = "".join(data.input_lines)
    print(_solve([input]))
