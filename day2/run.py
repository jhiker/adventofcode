from sys import argv
from collections import defaultdict
from enum import Enum

class Waypoint(Enum):
    Red = "r"
    Green = "g"
    Yellow = "y"
    Blue = "b"
    Violent = "v"
    Orange = "o"

def get_distance_repeating(start_pos: Waypoint, next_pos: Waypoint) -> int:
    repeating_string = [Waypoint(c) for c in "roygbvroygbvr"]
    start_i = None
    for c, value in enumerate(repeating_string):
        if value == start_pos and start_i is None:
            start_i = c
        elif value == next_pos and start_i is not None:
            assert start_i is not None
            return c - start_i

def greedy_approach() -> dict:
    points = "roygbvroygbvr"
    out = {}
    for point_ind in range(6):
        next_points = [Waypoint(p) for p in points[point_ind + 1:point_ind+7]]
        point_value = Waypoint(points[point_ind])
        out[point_value] = list(reversed(next_points))

    return out

def _parse_input(program_str: str):
    return [Waypoint(i) for i in program_str]

def exec_pt1(program_str):
    program = _parse_input(program_str)
    distance = 0
    start_location = Waypoint.Red
    for location in program:
        new_distance = get_distance_repeating(start_location, location)
        distance += new_distance
        start_location = location
    return distance

def exec_pt2(program_str):
    points_order_to_prioritize = greedy_approach()
    print(points_order_to_prioritize)
    program = _parse_input(program_str)
    distance = 0
    start_location = Waypoint.Red
    point_counts = defaultdict(int)
    order = [start_location]
    for location in program:
        point_counts[location] += 1
    while True:
        found = False
        for candidate_location in points_order_to_prioritize[start_location]:
            if point_counts[candidate_location] != 0:
                point_counts[candidate_location] -= 1
                distance += get_distance_repeating(start_location, candidate_location)
                start_location = candidate_location
                order.append(start_location)
                found = True
                break
        if found == False:
            # No candidates left
            return order, distance



if __name__ == "__main__":
    print(exec_pt1(argv[1]))
    print(exec_pt2(argv[1]))
