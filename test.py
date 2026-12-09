import os


projectDir = "/Users/main/Desktop/Pokemon-BattleSim/"
pokemonDir = projectDir + "gameObjects/pokemon/"

pokemonFiles = os.listdir(pokemonDir)

for fileName in pokemonFiles:
    if "ds" in fileName.lower():
        continue

    fullName = pokemonDir + fileName

    frontFileDir = fullName + "/front.txt"
    backFileDir = fullName + "/back.txt"

    print(frontFileDir)
    print(backFileDir)

    with open(frontFileDir, "w"):
        pass
    with open(backFileDir, "w"):
        pass