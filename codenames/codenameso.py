import random


def generate():
    # generate a 2d array of 5x5. initialized with innocent. (I)
    grid = [["I" for _ in range(5)] for _ in range(5)]
    # set random 9 to blue (B)
    blue_positions = random.sample(range(25), 9)
    # print(blue_positions)
    for pos in blue_positions:
        row = pos // 5
        col = pos % 5
        grid[row][col] = "B"
    # set random 8 to red (R)
    red_positions = random.sample([i for i in range(25) if i not in blue_positions], 8)
    # print(red_positions)
    for pos in red_positions:
        row = pos // 5
        col = pos % 5
        grid[row][col] = "R"
    # set one to assassin (A)
    assassin_position = random.choice(
        [i for i in range(25) if i not in blue_positions and i not in red_positions]
    )
    # print(assassin_position)
    row = assassin_position // 5
    col = assassin_position % 5
    grid[row][col] = "A"

    return grid
