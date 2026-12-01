from collections import Counter

from pathlib import Path



class InputData:
    def __init__(self, prefix):
        self.sample = Path(f"inputs/{prefix}sample.txt").read_text()
        self.input = Path(f"inputs/{prefix}input.txt").read_text()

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


print("It's time to save Christmas!")
day1()
