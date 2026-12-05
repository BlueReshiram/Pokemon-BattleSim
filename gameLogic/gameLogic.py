from enum import Enum
import os, Enums

#Class for pokemon moves
class Move():
    def __int__(self, move: Enums.Moves, pp: int=None):
        pass
        

#Class for each pokemon
class Pokemon():
    def __init__(
            self, 
            pokemon: Enums.PokemonList,
            level: int

        ):
        pass


#VARIBLES
pokemonBaseStats = {}
pokemonTypes = {}
pokemonMoves = {}

#Load the pokemon constants
def loadConstants():
    global pokemonBaseStats, pokemonTypes, pokemonMoves, projectDir, pokemonDir

    #File Directories
    projectDir = "/Users/main/Desktop/Pokemon-BattleSim/"
    pokemonDir = projectDir + "gameObjects/pokemon/"
    constantsDir = projectDir + "constants/"
    pokemonBaseStatsFileName = "pokemonBaseStats.txt"
    pokmeonTypesFileName = "pokemonTypes.txt"
    pokemonMovesFileName = "pokemonMoves.txt"

    #Constant Varibles
    pokemonBaseStats = {}
    pokemonTypes = {}
    pokemonMoves = {}

    #Gets the pokemon stats
    with open(constantsDir + pokemonBaseStatsFileName, "r") as file:
        for line in file:
            newLine = line.split(":")
            pokemon = Enums.PokemonList[newLine[0].strip("\n")]
            stats = newLine[1].split(",")
            baseStats = {}
            for stat in stats:
                individualStat = stat.split("-")
                baseStats[individualStat[0]] = int(individualStat[1].strip("\n"))

            pokemonBaseStats[pokemon] = baseStats

    #Gets the pokemon types
    with open(constantsDir + pokmeonTypesFileName, "r") as file:
        for line in file:
            newLine = line.split(":")
            pokemon = Enums.PokemonList[newLine[0].strip("\n")]
            types = newLine[1].split(",")
            for index, type in enumerate(types):
                types[index] = Enums.Types[type.strip("\n").upper()]

            pokemonTypes[pokemon] = types

    #Gets the pokemon moves
    with open(constantsDir + pokemonMovesFileName, "r") as file:
        for line in file:
            newLine = line.split(":")
            move = Enums.Moves[newLine[0].strip("\n")]
            moveData = {}
            for catagory in newLine[1].strip("\n").split(","):
                fullCat = catagory.split("*")
                cat = fullCat[0]
                val = fullCat[1].replace(";",",")
                if val.isnumeric():
                    val = int(val)
                moveData[cat] = val

            pokemonMoves[move] = moveData

    
#Calculute the effect a move has
def pokemonMoveEffects(
        moveName: str,
        userLevel: int,
        enemyLevel: int,
        userType: Enums.Types,
        enemyType: Enums.Types,
        userBaseStats: list,
        enemyBaseStats: list,
        enemyStage: Enums.InvulnerableStages,
        userMovePP: list,
        userStatsStage: list,
        enemyStagsStage: list,


    ):

    criticalHitRatio = 1/8

#Setup
def setup():
    global playerTeam, enemyTeam
    playerTeam = []
    enemyTeam = []

    loadConstants()
    

#Main function
def main():
    setup()


    """
    for pokemon in Pokemon:
        folderName = pokemon.name.lower()
        newpath = pokemonDir + folderName

        infoFilePath = newpath + "/info.txt"
        drawInstructionsFilePath = newpath + "/instructions.txt"

    """

main()

    