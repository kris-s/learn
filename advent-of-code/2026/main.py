from collections import Counter

from pathlib import Path



class InputData:
    def __init__(self, prefix):
        self.sample = Path(f"inputs/{prefix}sample.txt").read_text().strip()
        self.input = Path(f"inputs/{prefix}input.txt").read_text().strip()

        self.sample_lines = self.sample.splitlines()
        self.input_lines = self.input.splitlines()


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


print("It's time to save Christmas!")
day2()
