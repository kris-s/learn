from days import InputData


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


print("It's time to save Christmas!")
day4()
