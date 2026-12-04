from sys import argv
from collections import defaultdict


def _read_input(str):
    locations = set()
    for row_ind, row in enumerate(str):
        locations |= set([(row_ind, col_ind) for col_ind, value in enumerate(row) if value == '#' ])
    return locations

def find_rects(matrix: set[tuple[int, int]]):
    # False start here
    count_square = 0
    for upper_left_corner in matrix:
        upper_right_corners = [v for v in matrix if v != upper_left_corner and v[0] == upper_left_corner[0] and upper_left_corner[1] < v[1]]
        lower_left_corners = [v for v in matrix if v != upper_left_corner and v[1] == upper_left_corner[1] and upper_left_corner[0] > v[0]]
        for upper_right_corner in upper_right_corners:
            for lower_left_corner in lower_left_corners:
                lower_right_corner_candidate = (lower_left_corner[0], upper_right_corner[1])
                if lower_right_corner_candidate in matrix:
                    count_square += 1
                    print(upper_left_corner, upper_right_corner, lower_left_corner, lower_right_corner_candidate)

    return count_square


def find_squares(matrix: set[tuple[int, int]]):
    count_square = 0
    for upper_left_corner in matrix:
        upper_right_corners = [v for v in matrix if v[0] == upper_left_corner[0] and upper_left_corner[1] < v[1]]
        for upper_right_corner in upper_right_corners:
            length =  upper_right_corner[1] - upper_left_corner[1]
            lower_left_corner_candidate = (upper_left_corner[0] + length, upper_left_corner[1])
            if lower_left_corner_candidate in matrix:
                lower_right_corner_candidate = (lower_left_corner_candidate[0], upper_right_corner[1])
                if lower_right_corner_candidate in matrix:
                    count_square += 1
                    print(upper_left_corner, upper_right_corner, lower_left_corner_candidate, lower_right_corner_candidate)

    return count_square

def print_square(x_size, y_size, points):
    for x in range(x_size):
        print("".join("#" if (x, y) in points else "." for y in range(y_size)))

def find_rotated_squares(matrix: set[tuple[int, int]]):
    for top_left_corner in matrix:
        top_corner_x, top_corner_y = top_left_corner

        for top_right_corner in matrix:
            top_right_corner_x, top_right_corner_y = top_right_corner
            if top_right_corner_x > top_corner_x and top_right_corner_y >= top_corner_y:
                dist_x = top_right_corner_x - top_corner_x
                dist_y = top_right_corner_y - top_corner_y
                bottom_left_corner = top_corner_x + dist_y, top_corner_y - dist_x
                if bottom_left_corner not in matrix:
                    continue
                bottom_right_corner = top_right_corner_x + dist_y, top_right_corner_y - dist_x
                if bottom_right_corner in matrix:
                    print_square(10, 10, {top_left_corner, top_right_corner, bottom_left_corner, bottom_right_corner})
                    yield {top_left_corner, top_right_corner, bottom_left_corner, bottom_right_corner}



if __name__ == "__main__":
    with open(argv[1]) as fi:
        output = _read_input(fi.readlines())
        count = find_squares(output)
        rotated_squares = list(find_rotated_squares(output))
        print(rotated_squares, len(rotated_squares))
