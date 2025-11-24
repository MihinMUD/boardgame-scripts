import os
import random

print("Welcome to the Chameleon Selector!")
numOfPlayers = input("Number of players (3-8):")
numOfPlayers = numOfPlayers.strip()
chameleonIndex = random.randint(0, int(numOfPlayers) - 1)
# selected word is a grid coordinate such A4
selectedWord = random.choice(
    [
        "A1",
        "A2",
        "A3",
        "A4",
        "B1",
        "B2",
        "B3",
        "B4",
        "C1",
        "C2",
        "C3",
        "C4",
        "D1",
        "D2",
        "D3",
        "D4",
    ]
)

for i in range(int(numOfPlayers)):
    os.system("cls" if os.name == "nt" else "clear")
    print("Pass the device to the next player and press Enter when ready...")
    input()
    if i == chameleonIndex:
        print("You are the CHAMELEON!")
        print("Try to blend in and guess the secret word!")
    else:
        print("You are a REGULAR PLAYER.")
        print(f"The secret word is at position: {selectedWord}")
    print("\nPress Enter after you've memorized your role...")
    input()
