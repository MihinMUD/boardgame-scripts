import random

import codenamesd
import codenameso

gameType = input("Game Type (O/D): ").lower()
theme = input("Theme: ")
if theme == "":
    theme = "original"

with open(f"lists/{theme}", "r") as file:
    wordlist = [line.strip() for line in file.readlines()]

# Grid dimensions and counts
grid_rows = 5
grid_cols = 5
num_words = grid_rows * grid_cols


# Create an Original Grid with words
selected_words = random.sample(wordlist, num_words)
grid = [selected_words[i * grid_cols : (i + 1) * grid_cols] for i in range(grid_rows)]


# -------------------------
# Utility: Print the grids
# -------------------------
def print_grid(grid, title):
    print(title)

    # Determine column widths dynamically
    col_widths = [max(len(row[i]) for row in grid) for i in range(len(grid[0]))]

    # Generate border based on column widths
    border = "+" + "+".join("-" * (w + 2) for w in col_widths) + "+"

    print(border)
    for row in grid:
        print(
            "| "
            + " | ".join(f"{row[i]:<{col_widths[i]}}" for i in range(len(row)))
            + " |"
        )
        print(border)
    print()


print_grid(grid, "Original Grid")

if gameType == "o":
    print("Original Game")
    print_grid(codenameso.generate(), "Clue Card")
else:
    print("Duet Game")
    grid_1, grid_2 = codenamesd.generate()
    print_grid(grid_1, "Player 1")
    print_grid(grid_2, "Player 2")
