import random


def generate():
    # Create player grids filled initially with "I" (for Innocent)
    grid_1 = [["I" for _ in range(5)] for _ in range(5)]
    grid_2 = [["I" for _ in range(5)] for _ in range(5)]

    # ------------------------
    # Step 1: Place Assassins
    # -------------------------
    # Get assassin positions. One assasin should overlap. 3 assasins per player.
    assassin_positions = random.sample(range(25), 3)
    assassin_positions_1 = assassin_positions[:2]  # First two for Player grid_1
    assassin_positions_2 = assassin_positions[1:]  # Last two for Player grid_2

    for pos in assassin_positions_1:
        row, col = divmod(pos, 5)
        grid_1[row][col] = "A"

    for pos in assassin_positions_2:
        row, col = divmod(pos, 5)
        grid_2[row][col] = "A"

    # -------------------------
    # Step 2: Place Green Cards
    # -------------------------
    # First, determine positions available for green cards (no assassin positions)
    available_positions = [pos for pos in range(25) if pos not in assassin_positions]

    # 2a. Choose exactly 3 positions for overlapping green cards.
    overlap_positions = random.sample(available_positions, 3)

    # Remove these overlapping positions from the available pool.
    available_positions = [
        pos for pos in available_positions if pos not in overlap_positions
    ]

    # 2b. For Player 1, pick 6 unique positions.
    unique_green_1 = random.sample(available_positions, 6)

    # Remove Player 1's unique green positions from the available pool.
    available_positions = [
        pos for pos in available_positions if pos not in unique_green_1
    ]

    # 2c. For Player 2, pick 6 unique positions.
    unique_green_2 = random.sample(available_positions, 6)

    # Create final sets for each grid:
    green_positions_1 = set(overlap_positions) | set(unique_green_1)
    green_positions_2 = set(overlap_positions) | set(unique_green_2)

    # -------------------------
    # Step 3: Assign Green Cards
    # -------------------------
    for pos in green_positions_1:
        row, col = divmod(pos, 5)
        grid_1[row][col] = "G"

    for pos in green_positions_2:
        row, col = divmod(pos, 5)
        grid_2[row][col] = "G"

    return grid_1, grid_2
