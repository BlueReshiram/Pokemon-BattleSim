import os, Enums, math

#VARIBLES
pokemonBaseStats = {}
pokemonTypes = {}
pokemonMoves = {}



#Class for pokemon moves
class Move():
    def __int__(self, move: Enums.Moves, PP: int=None):
        self.move = move
        self.maxPP = getDefualtMovePP(move)
        if PP==None:
            self.pp = self.maxPP
        else:
            if PP < self.maxPP and PP >= 0:
                self.pp = PP
        self.accuracy = getDefualtMoveAccuracy(move)
        self.effect = getDefautlMoveEffect(move)
        self.catagory = getDefualtMoveCatagory(move)
        self.type = getDefualtMoveType(move)
        self.power = getDefualtMovePower(move)
        self.canUse = True

    def disable(self):
        self.canUse = False
    def enable(self):
        self.canUse = True
    def isEnabled(self) -> bool:
        return self.canUse

    def getMove(self) -> Enums.Moves:
        return self.move
    def getMaxPP(self) -> int:
        return self.maxPP
    def getType(self) -> Enums.Types:
        return self.type
    def getAccuracy(self) -> int:
        return self.accuracy
    def getDescription(self) -> str:
        return self.effect
    def getPower(self) -> int:
        return self.getPower
    def getCatagory(self) -> Enums.MoveCatagories:
        return self.catagory

    def getPP(self) -> int:
        return self.pp
    def lowerPP(self) -> bool:
        if self.pp > 0:
            self.pp -= 1
            return True
        return False
    def gainPP(self) -> bool:
        if self.pp < self.maxPP:
            self.pp += 1
            return True
        return False
    def setPP(self, PP: int) -> bool:
        if PP >= 0 and PP <= self.maxPP:
            self.pp = PP
            return True
        return False

#Moveset class
class MoveSet():
    def __int__(self, move1: Move, move2: Move, move3: Move, move4: Move):
        self.moves = [move1, move2, move3, move4]

    def validMoveIndex(index: int) -> bool:
        if index < 0:
            return False
        if index > 3:
            return False
        return True
    def invalidMoveIndex(index: int) -> bool:
        if index < 0:
            return True
        if index > 3:
            return True
        return False

    def getMove(self,num: int=0) -> Move:
        if self.validMoveIndex(num):
            return self.moves[num]

    def getMoves(self) -> list[Move]:
        return self.moves
    
    def changeMove(self, index: int, move: Move) -> bool:
        if self.validMoveIndex:  
            self.moves[index] = move
            return True
        return False


#Class for each pokemon
class Pokemon():
    def __init__(
            self, 
            pokemon: Enums.PokemonList,
            level: int,
            moveset: MoveSet

        ):

        self.statusEffects = []
        self.invulnerableStages = []
        

        self.pokemon = pokemon
        self.moveset = moveset
        self.level = level

        self.types = getPokemonTypes(pokemon)

        self.baseStats = {
            Enums.Stats.HP : getBaseHPStat(pokemon),
            Enums.Stats.ATTACK : getBaseAttackStat(pokemon),
            Enums.Stats.DEFENSE : getBaseDefenseStat(pokemon),
            Enums.Stats.SPEED : getBaseSpeedStat(pokemon),
            Enums.Stats.SPATTACK : getBaseSPAttackStat(pokemon),
            Enums.Stats.SPDEFENSE : getBaseSPDefenseStat(pokemon)
        }
        
        self.statStages = {
            Enums.Stats.ATTACK : 0,
            Enums.Stats.DEFENSE : 0,
            Enums.Stats.SPEED : 0,
            Enums.Stats.SPATTACK : 0,
            Enums.Stats.SPDEFENSE : 0
        }

        self.recalculateStats()

        self.recalculateBattleStats()

        self.hp = self.HPStat



    def calculateBattleStat(stage, stat):
        if stage > 0:
            return stat * ((2 + stage) / 2)
        elif stage < 0:
            return stat * (2 / (2 + abs(stage)))
        else:
            return stat

    def calculateStat(baseStat, level):
        return ( ( ( (baseStat*2) + 46 ) * level ) / 100 ) + 5

    def recalculateBattleStats(self):
        self.battleStats = {
            Enums.Stats.ATTACK : self.calculateBattleStat(self.attackStage, self.AttackStat),
            Enums.Stats.DEFENSE : self.calculateBattleStat(self.defenseStage, self.DefenseStat),
            Enums.Stats.SPEED : self.calculateBattleStat(self.speedStage, self.SpeedStat),
            Enums.Stats.SPATTACK : self.calculateBattleStat(self.SPAttackStage, self.SPAttackStat),
            Enums.Stats.SPDEFENSE : self.calculateBattleStat(self.SPDefenseStage, self.SPDefenseStat)
        }


    def recalculateStats(self):
        self.stats = {
            Enums.Stats.HP : self.calculateStat(getBaseHPStat(self.pokemon), self.level),
            Enums.Stats.ATTACK : self.calculateStat(getBaseAttackStat(self.pokemon), self.level),
            Enums.Stats.DEFENSE : self.calculateStat(getBaseDefenseStat(self.pokemon), self.level),
            Enums.Stats.SPEED : self.calculateStat(getBaseSpeedStat(self.pokemon), self.level),
            Enums.Stats.SPATTACK : self.calculateStat(getBaseSPAttackStat(self.pokemon), self.level),
            Enums.Stats.SPDEFENSE : self.calculateStat(getBaseSPDefenseStat(self.pokemon), self.level)
        }

    def resetAllStats(self):
        self.recalculateStats()
        self.recalculateBattleStats()

    def levelUp(self):
        self.level += 1
        self.resetAllStats()

    def setLevel(self, level: int):
        self.level = level
        self.resetAllStats()
        hpStat = self.getStat(Enums.Stats.HP)
        if hpStat < self.hp:
            self.hp = hpStat

    def getTypes(self):
        return self.types

    def getBaseStat(self, stat: Enums.Stats):
        return self.baseStats.get(stat)
    
    def getStat(self, stat: Enums.Stats):
        return self.stats.get(stat)
    
    def getStage(self, stat: Enums.Stats):
        return self.statStages.get(stat)

    def increaseStage(self, stat: Enums.Stats, num: int=1) -> bool:
        if self.getStage(stat) + num <= 6 and self.getStage(stat) + num >= -6:
            self.statStages[stat] += num
            return True
        else:
            return False

    def decreaseStage(self, stat: Enums.Stats, num: int=1) -> bool:
        if self.getStage(stat) - num <= 6 and self.getStage(stat) - num >= -6:
            self.statStages[stat] -= num
            return True
        else:
            return False

    def setStage(self, stat: Enums.Stats, stage: int) -> bool:
        if stage <= 6 and stage >= -6:
            self.statStages[stat] = stage
            return True
        return False

    def resetHP(self):
        self.hp = self.getStat(Enums.Stats.HP)

class PokemonTeam():
    def __init__(
            self,
            pokemon1: Pokemon = None,
            pokemon2: Pokemon = None,
            pokemon3: Pokemon = None,
            pokemon4: Pokemon = None,
            pokemon5: Pokemon = None,
            pokemon6: Pokemon = None,
        ):

        pokemons = [pokemon1, pokemon2, pokemon3, pokemon4, pokemon5, pokemon6]

        for pokemon in pokemons:
            if pokemon == None:
                pokemons.remove(pokemon)

        self.pokemons = pokemons

    def removePokemon(self, pokemon: Pokemon):
        if pokemon in self.pokemons:
            self.pokemons.remove(pokemon)
            return True
        return False
    def popPokemon(self, index: int) -> bool:
        if index < len(self,self.pokemons):
            self.pokemons.pop(index)
            return True
        return False

    def getPokemons(self) -> list[Pokemon]:
        return self.pokemons
        

    def getPokemon(self, index: int) -> Pokemon:
        if index < len(self.pokemons):
            return self.pokemons[index]
        else:
            return None

    def getTeamSize(self) -> int:
        return len(self.pokemons)



def getDefualtMovePP(move: Enums.Moves):
    return pokemonMoves.get(move).get("PP")

def getDefualtMoveCatagory(move: Enums.Moves):
    return pokemonMoves.get(move).get("Category")

def getDefualtMoveType(move: Enums.Moves):
    return pokemonMoves.get(move).get("Type")

def getDefautlMoveEffect(move: Enums.Moves):
    return pokemonMoves.get(move).get("Effect")

def getDefualtMoveAccuracy(move: Enums.move):
    accuracy = pokemonMoves.get(move).get("Accuracy")
    if accuracy < 0:
        return None
    return accuracy

def getDefualtMovePower(move: Enums.Moves):
    power = pokemonMoves.get(move).get("Power")
    if power < 0:
        return None
    return power

def getBaseHPStat(pokemon: Enums.PokemonList):
    return pokemonBaseStats.get(pokemon).get("HP")

def getBaseAttackStat(pokemon: Enums.PokemonList):
    return pokemonBaseStats.get(pokemon).get("ATTACK")

def getBaseDefenseStat(pokemon: Enums.PokemonList):
    return pokemonBaseStats.get(pokemon).get("DEFENSE")

def getBaseSPAttackStat(pokemon: Enums.PokemonList):
    return pokemonBaseStats.get(pokemon).get("SPATK")

def getBaseSPDefenseStat(pokemon: Enums.PokemonList):
    return pokemonBaseStats.get(pokemon).get("SPDEF")

def getBaseSpeedStat(pokemon: Enums.PokemonList):
    return pokemonBaseStats.get(pokemon).get("SPEED")

def getPokemonTypes(pokemon: Enums.PokemonList):
    return pokemonTypes.get(pokemon)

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
            newLine = line.strip("\n").split(":")
            move = Enums.Moves[newLine[0].strip("\n")]
            moveData = {}
            for catagory in newLine[1].strip("\n").split(","):
                fullCat = catagory.split("*")
                cat = fullCat[0]
                val = fullCat[1].replace(";",",")
                if val.isnumeric():
                    val = int(val)
                if val in Enums.pokemonTypes:
                    val = Enums.Types[val.upper]
                if val=="Physcial" or val=="Special" or val=="Status":
                    val = Enums.MoveCatagories[val.upper()]
                moveData[cat] = val

            pokemonMoves[move] = moveData

    
#Calculute the effect a move has
def pokemonMoveEffects(
        moveName: str,
        userLevel: int,
        enemyLevel: int,
        userType: Enums.Types,
        enemyType: Enums.Types,
        userBaseStats: list[float],
        enemyBaseStats: list[float],
        enemyStage: Enums.InvulnerableStages,
        userMovePP: list[int],
        userStatsStage: list[int],
        enemyStagsStage: list[int],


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


main()

    