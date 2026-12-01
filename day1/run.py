from sys import argv
from collections import defaultdict

def _get_input(fn):
    with open(fn) as fi:
        result = [int(i) for i in fi]
    return result

def execute(fn, direction_func, sum_func):
    ids = _get_input(fn)
    count_dict = defaultdict(int)
    for id in ids:
        count_dict[id] += 1
    output = {}
    for value, count in count_dict.items():
        if len(output.keys()) < 3:
            output[value] = count
        else:
            min_count = sum_func(output.values())
            if direction_func(min_count, count):
                # Replace value of minimum in q if count is higher
                min_value = next(k for k, v in output.items() if v == min_count)
                del output[min_value]
                output[value] = count

    product = 1
    for k in output:
        product *= k
    return product

def most_often(fn):
    return execute(fn, lambda old_c, new_c: old_c < new_c, min)

def least_often(fn):
    return execute(fn, lambda old_c, new_c: old_c > new_c, max)


if __name__ == "__main__":
    print(most_often(argv[1]))
    print(least_often(argv[1]))
