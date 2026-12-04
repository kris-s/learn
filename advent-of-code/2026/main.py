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
                    # print(f"square of size {size} origin: {x},{y}")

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


print("It's time to save Christmas!")
day3()
