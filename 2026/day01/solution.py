import typing

def parse_input(filename: str) -> int:
    with open(filename) as f:
        return list(map(int, f.readlines()))

def count_number_frequency(numbers: List[int]) -> Dict[int, int]:
        return {x:numbers.count(x) for x in set(numbers)}

def get_extreme_values(d: Dict[int, int], count=3, highest=True) -> List[int]:

    # Convert the dict into a list of tuples then sort by the second item
    sorted_items = sorted(
        list(d.items()),
        key=lambda x: x[1],
        reverse=highest
    )

    # Return just the first value
    return [x[0] for x in sorted_items[0:count]]
    
def multiply_list(l: List[int]) -> int:
    total = l[0]
    for value in l[1:]:
        total *= value
    return total

if __name__ == "__main__":
    numbers = parse_input("input.txt")
    frequency = count_number_frequency(numbers)
    most_common = get_extreme_values(frequency)
    least_common = get_extreme_values(frequency, highest=False)

    print(
        f'The ID\'s of gizmos, contraptions, and apparatuses must be:', 
        ', '.join(str(x) for x in most_common)
    )
    print(
        f'The ID\'s of thingamabobs, thingamajigs, and screws must be:', 
        ', '.join(str(x) for x in least_common)
    )
    print("Part 1 Solution:", multiply_list(most_common))
    print("Part 2 Solution:", multiply_list(least_common))
