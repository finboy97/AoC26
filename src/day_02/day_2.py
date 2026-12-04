lazy import copy

PATTERN = 'roygbv'


def track_path(path):

    total_steps = 0
    current_pos = 0
    for x in path:

        current_pos, steps = calc_lengths(x, current_pos)
        total_steps += steps
    return total_steps
    

def calc_lengths(seeking, start_num):

    # general plan:
    # For each letter in the pattern, iterate along roygbv until a match is found.
    # If we reach the end of roygbv, reset current pos to 0 and start again.
    # Add 1 every time we make a step.

    current_pos = start_num
    steps = 0
    # total_count
    while True:
        if current_pos +1 == len(PATTERN):
            current_pos = 0
        else:
            current_pos += 1

        steps += 1
        if PATTERN[current_pos] == seeking:
            return current_pos, steps


def find_furthest(current_chars, current_letter):
    print(current_chars, current_letter)
    current_letter_pos = PATTERN.index(current_letter)
    remaining = copy.copy(current_chars)
    remaining.remove(current_letter)

    while len(remaining) != 1:
        if current_letter_pos +1 == len(PATTERN):
            current_letter_pos = 0
        else:
            current_letter_pos += 1
        if PATTERN[current_letter_pos] in remaining:
            remaining.remove(PATTERN[current_letter_pos])
    return remaining[0]
        


def reorder_path(path):
    current_letter = 'r'
    current_chars = [x for x in "roygbv" if x in path]
    # current_chars += 'r'
    new_path = ""
    while len(current_chars) != 1:
        print(current_chars)
        next_furthest = find_furthest(current_chars, current_letter)
        new_path = new_path + (current_letter * path.count(current_letter))
        current_chars.remove(current_letter)
        current_letter = next_furthest
    new_path = new_path + (current_letter * path.count(current_letter))
    return new_path

    # for x in len()


if __name__ == "__main__":
    # print(track_path("vvvvvv"))
    # new_path = reorder_path('rybryb')
    # print(track_path(new_path))

    with open("tests/day_02/test_input_2.txt") as f:
        for x in f:
            # print(track_path(x.strip()))
            new_path = reorder_path(x.strip())
            print(track_path(new_path))
            
    

# Problems
# The path itself is not predefined - it will need to keep growing (unless we find an algorithm for it?)
# We need to count the difference between points.
# Circular array would solve having to increase the length...
# difference between a letter and itself is always 6


# part b - rearranging the instruction sequence for maximum distance. 
# Step 1 - find maximum distance from current position
# Find all instances of that letter (as it will now be 6)
# Find the next letter - repeat.
# Continue until all letters are done. 
# Rearrange the letters first. Calculate distances second.
# Are there ever cases where it is NOT always in sequence? Don't think so...
# I could do this by flipping the counter for next path to decrement and remove letters from the set.