from days import InputData

from itertools import product


def day5():
    data = InputData("d5")

    def _microwave_cached(display, instructions):
        cache = getattr(_microwave_cached, "cache", None)
        if cache is None:
            _microwave_cached.cache = {}

        if instructions[:-1] in _microwave_cached.cache:
            display = _microwave_cached.cache[instructions[:-1]]
            start = -1
        else:
            display = display
            start = 0

        current_display = display

        for inst in instructions[start:]:
            current_display = display
            # strip brackets
            inst = inst[1:-1]
            display_value = int(display)

            if '*' in inst:
                display = str(display_value * int(inst[1:]))
            elif '/' in inst:
                display = str(display_value // int(inst[1:]))
            elif '->' in inst:
                target, replacement = inst.split('->')
                display = display.replace(target, replacement)
            elif 'oct' == inst:
                display = str(oct(display_value))[2:]
            elif 'bksp' == inst:
                if len(display) == 1:
                    display = '0'
                else:
                    display = display[:-1]
            else:
                if display == '0':
                    display = inst
                else:
                    display += inst

            if len(display) > 4:
                display = current_display

        _microwave_cached.cache[instructions] = display

        return display

    results = set()

    # buttons = data.sample.split()
    buttons = data.input.split()

    for i in range(1, 4):
        for perm in product(buttons, repeat=i):
            result = _microwave_cached('0', perm)
            results.add(result)

    print("part 5a:", sum(int(r) for r in results))

    all_results = results
    results = set()

    for i in range(1, 8):
        print(f"repeat={i}")
        for perm in product(buttons, repeat=i):
            results.add(_microwave_cached('0', perm))
        print(sum(int(r) for r in results))

    all_results = all_results | results
    new_results = all_results - results
    results = set()

    for c, seed_value in enumerate(list(new_results)):
        if c % 100 == 0:
            print("c=", c)

        for i in range(1, 5):
            for perm in product(buttons, repeat=i):
                results.add(_microwave_cached(seed_value, perm))

    all_results = all_results | results
    new_results = all_results - results
    results = set()

    for c, seed_value in enumerate(list(new_results)):
        if c % 100 == 0:
            print("c=", c)

        for i in range(1, 5):
            for perm in product(buttons, repeat=i):
                results.add(_microwave_cached(seed_value, perm))

    all_results = all_results | results
    new_results = all_results - results
    results = set()

    for c, seed_value in enumerate(list(new_results)):
        if c % 100 == 0:
            print("c=", c)

        for i in range(1, 5):
            for perm in product(buttons, repeat=i):
                results.add(_microwave_cached(seed_value, perm))

    print("part 5b:", sum(int(r) for r in all_results))


print("It's time to save Christmas!")
day5()
