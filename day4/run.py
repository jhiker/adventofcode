from enum import Enum
from sys import argv

class Code(Enum):
    ANY = '?'
    BLUE = 'b'
    GREEN = 'g'
    ORANGE = 'o'
    VIOLENT = 'v'
    YELLOW = 'y'
    RED = 'r'

def _read_input(fn):
    with open(fn) as fi:
        for line in fi.readlines():
            s = line.strip()
            yield [Code(c) for c in s]

def find_optimal(codes: list[Code]):
    print(codes)
    for target_len in range(1, len(codes) + 1):
        fixed_codes = {}
        failed = False
        for start_i in range(0, len(codes), target_len):
            code_fragment = codes[start_i: start_i + target_len]
            for i, code in enumerate(code_fragment):
                if code == Code.ANY:
                    continue
                else:
                    if i not in fixed_codes:
                        fixed_codes[i] = code
                    elif fixed_codes[i] != code:
                        failed = True
        if not failed:
            return fixed_codes, target_len


def exec():

    sum_l = 0
    for codes in _read_input(argv[1]):
        result, l = find_optimal(codes)
        print(result, l)
        sum_l += l
    print(sum_l)

def exec2():
    with open(argv[1]) as fn:
        code_string = fn.read().replace("\n", "").strip()
        codes = [Code(c) for c in code_string]
        result, l = find_optimal(codes)
        print(result, l)

exec()
exec2()
