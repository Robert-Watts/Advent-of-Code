import typing

WAYPOINT_ORDER = ["r", "o", "y", "g", "b", "v"]
STARTING_WAYPOINT = "r"

def parse_input(filename: str) -> str:
    with open(filename) as f:
        return f.readline()

def calculate_distance(program: str):    
    distance = 0

    previous_waypoint = STARTING_WAYPOINT

    for current_waypoint in program:
        current_waypoint_pos = WAYPOINT_ORDER.index(current_waypoint) + 1
        previous_waypoint_pos = WAYPOINT_ORDER.index(previous_waypoint) + 1

        if previous_waypoint_pos < current_waypoint_pos:
            distance += current_waypoint_pos - previous_waypoint_pos
        elif previous_waypoint_pos > current_waypoint_pos:
            distance += len(WAYPOINT_ORDER) - previous_waypoint_pos + current_waypoint_pos
        else:
            distance += len(WAYPOINT_ORDER)

        previous_waypoint = current_waypoint

    return distance

def calculate_longest_possible_distance(program: str):

    # This is not very efficent but it allows reuse of the function from part 1.
    letter_count = {WAYPOINT_ORDER.index(x):program.count(x) for x in set(program)}
    start_pos = WAYPOINT_ORDER.index(STARTING_WAYPOINT)
    sorted_letters = sorted(
        letter_count.items(),
        key=lambda item: (start_pos - item[0]) % len(WAYPOINT_ORDER),
    )

    return calculate_distance(''.join(WAYPOINT_ORDER[letter_pos] * count for letter_pos, count in sorted_letters))



if __name__ == "__main__":
    program = parse_input("input.txt")
    distanced_traveled = calculate_distance(program)
    longest = calculate_longest_possible_distance(program)

    print("Part 1 Solution (Distanced Traveled):", distanced_traveled)
    print("Part 2 Solution (Longest Possible Distance):", longest)
    