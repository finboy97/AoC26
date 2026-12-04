# read in a grid
# Count the number of times 4 corners of a square each have trees.
# Do something like taking a point, making square, adding to set of tree squares
# Look downwards and across only. That way no repetition when you move down a line (don't need to look up and left)


sample = """.....
.....
.##..
.##..
.....
"""


def get_squares(grid, pos):
    width = len(grid[0])
    height = len(grid)
    cur_x = pos["x"]
    cur_y = pos["y"]

    squares = []
    next_x = cur_x + 1
    next_y = cur_y + 1

    while next_x <= width - 1 and next_y < height - 1:
        squares.append(
            {
                "top_left": (cur_x, cur_y),
                "top_right": (next_x, cur_y),
                "bottom_left": (cur_x, next_y),
                "bottom_right": (next_x, next_y),
            }
        )

        next_x += 1
        next_y += 1

    return squares


def find_squares(grid):

    total_tree_squares = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            squares_to_check = get_squares(grid, {"x": x, "y": y})
            for item in squares_to_check:
                if (
                    (grid[item["top_left"][1]][item["top_left"][0]] == "#")
                    and (grid[item["top_right"][1]][item["top_right"][0]] == "#")
                    and (grid[item["bottom_left"][1]][item["bottom_left"][0]] == "#")
                    and (grid[item["bottom_right"][1]][item["bottom_right"][0]] == "#")
                ):
                    total_tree_squares += 1

    print(total_tree_squares)
    


if __name__ == "__main__":
    with open("tests/day_03/input_3.txt") as f:
        find_squares(f.read().split("\n"))
