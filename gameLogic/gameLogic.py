import os, Enums, math, random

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

class StatusEffect():
    def __init__(
            self, 
            effect: Enums.StatusEffects,
            duration: int,
            pokemon: Pokemon
        ):

        self.effect = effect
        self.duration = duration
        self.pokemon = pokemon

    def getPokemon(self):
        return self.pokemon

    def getRemainingDuration(self):
        return self.duration

    def getEffect(self):
        return self.effect

    def nextTurn(self):
        self.duration -= 1
        if self.duration == 0:
            self.endEffect()

    def endEffect(self):
        self.pokemon.removeStatusEffect(self)

#Class for each pokemon
class Pokemon():
    def __init__(
            self, 
            pokemon: Enums.PokemonList,
            level: int,
            moveset: MoveSet

        ):

        self.statusEffects: list[StatusEffect] = []
        self.invulnerableStages: list[Enums.InvulnerableStages] = []
        
        self.pokemon = pokemon
        self.moveset = moveset
        self.level = level

        self.name = str(pokemon.value)[0] + "".join(list(str(pokemon.value).lower())[1:])

        #Special Cases
        if pokemon == Enums.PokemonList.NIDORAN_F_:
            self.name = "Nidoran F"
        if pokemon == Enums.PokemonList.NIDORAN_M_:
            self.name = "Nidoran M"
        if pokemon == Enums.PokemonList.MR_MIME:
            self.name = "Mr Mime"

        self.types = getPokemonTypes(pokemon)

        self.baseStats = {
            Enums.Stats.HP : getBaseHPStat(pokemon),
            Enums.Stats.ATTACK : getBaseAttackStat(pokemon),
            Enums.Stats.DEFENSE : getBaseDefenseStat(pokemon),
            Enums.Stats.SPEED : getBaseSpeedStat(pokemon),
            Enums.Stats.SPATTACK : getBaseSPAttackStat(pokemon),
            Enums.Stats.SPDEFENSE : getBaseSPDefenseStat(pokemon)
        }
        
        self.resetStatStages()

        self.recalculateStats()

        self.recalculateBattleStats()

        self.hp = self.HPStat



    def calculateBattleStat(stage, stat):
        if stage > 0:
            return int(stat * ((2 + stage) / 2))
        elif stage < 0:
            return int(stat * (2 / (2 + abs(stage))))
        else:
            return stat

    def calculateStat(baseStat, level):
        return int(( ( ( ( baseStat * 2 ) + 46 ) * level ) / 100 ) + 5)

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

    def resetStatStages(self):
        self.statStages = {
            Enums.Stats.ATTACK : 0,
            Enums.Stats.DEFENSE : 0,
            Enums.Stats.SPEED : 0,
            Enums.Stats.SPATTACK : 0,
            Enums.Stats.SPDEFENSE : 0
        }

    def resetAllStats(self):
        self.recalculateBattleStats()
        self.recalculateStats()

    def getLevel(self) -> int:
        return self.level

    def levelUp(self):
        self.level += 1
        self.resetAllStats()

    def setLevel(self, level: int):
        self.level = level
        self.resetAllStats()
        hpStat = self.getStat(Enums.Stats.HP)
        if hpStat < self.hp:
            self.hp = hpStat

    def getTypes(self) -> Enums.Types:
        return self.types

    def getBaseStat(self, stat: Enums.Stats):
        return self.baseStats.get(stat)
    
    def getStat(self, stat: Enums.Stats):
        return self.stats.get(stat)

    def getBattleStat(self, stat: Enums.Stats):
        return self.baseStats.get(stat)

    #Stages:
    def getStage(self, stat: Enums.Stats):
        return self.statStages.get(stat)

    def increaseStatStage(self, stat: Enums.Stats, num: int=1) -> bool:
        if self.getStage(stat) + num <= 6 and self.getStage(stat) + num >= -6:
            self.statStages[stat] += num
            return True
        else:
            return False

    def decreaseStatStage(self, stat: Enums.Stats, num: int=1) -> bool:
        if self.getStage(stat) - num <= 6 and self.getStage(stat) - num >= -6:
            self.statStages[stat] -= num
            return True
        else:
            if self.getStage(stat) - num < 0:
                self.statStages[stat] = -6
            else:
                self.statStages[stat] = 6
            return False

    def setStage(self, stat: Enums.Stats, stage: int) -> bool:
        if stage <= 6 and stage >= -6:
            self.statStages[stat] = stage
            return True
        return False

    #Reset Pokemon's HP
    def resetHP(self):
        self.hp = self.getStat(Enums.Stats.HP)

    def getHP(self):
        return self.hp

    def damage(self, damage: int):
        hp -= damage

    def heal(self, hp: int):
        self.hp += hp



    #Status Effects:
    def addStatusEffect(self, effect: StatusEffect) -> bool:
        if effect not in self.statusEffects:
            self.statusEffects.append(effect)
            return True
        return False

    def removeStatusEffect(self, effect: StatusEffect) -> bool:
        if effect in self.statusEffects:
            self.statusEffects.remove(effect)
            return True
        return False

    def getStatusEffects(self) -> list[StatusEffect]:
        return self.statusEffects

    def getBaseStatusEffects(self) -> list[Enums.StatusEffects]:
        baseStatuseffects = []
        for effect in self.statusEffects:
            baseStatuseffects.append(effect.getEffect())

        return baseStatuseffects

    def hasStatusEffect(self, effect: Enums.StatusEffects) -> bool:
        baseEffects = self.getBaseStatusEffects()
        if effect in baseEffects:
            return True
        return False

    #Invulnerable:
    def getInvulnerableStages(self) -> list[Enums.InvulnerableStages]:
        return self.invulnerableStages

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

class damageParameters():
    def __init__(
        self,
        power: int, 
        attack: int, 
        defense : int,
        crit: bool,
        level: int,
        type1: float,
        type2: float,
        stab: float
    ):
        self.power = power
        self.attack = attack
        self.defense = defense
        if crit == True:
            self.crit = 2
        else:
            self.crit = 1
        self.level = level
        self.type1 = type1
        self.type2 = type2
        self.stab = stab

def calculateDamage(inputs: damageParameters) -> int:
    val1 = math.floor( ( (2*inputs.level*inputs.crit) / 5 ) + 2 )
    val2 = math.floor( ( val1 * inputs.power * inputs.attack ) / inputs.defense )
    val3 = math.floor( val2 / 50 )
    if val3 > 997:
        val3 = 997
    val4 = math.floor( ( val3 + 2 ) * inputs.stab )
    val5 = math.floor( val4 * inputs.type1 )
    val6 = val5 * inputs.type2
    if val6 != 1:
        val7 = math.floor(val6 * ( random.randint(217, 255) / 255 ) )
    else:
        val7 = math.floor(val6)

    return int(val7)

def percentChance(percent: int):
    if percent >= random.randrange(0,100):
        return True
    else:
        return False
    
#Calculute the effect a move has
def pokemonMoveEffects(
        move: Move,
        enemyPokemon: Pokemon,
        userPokemon: Pokemon
    ):



    #MOVES TO BE IMPLEMENTED (That I don't know how to right now):
    # -Bide

    userPokemon.recalculateBattleStats()
    enemyPokemon.recalculateBattleStats()

    criticalHitRatio = 1/8

    isCrit = False
    if (random.randrange(0,10000000)/10000000) < criticalHitRatio:
        isCrit = True

    type1 = 1.0 #To be changed
    type2 = 1.0 #To be changed

    stab = 1.0
    if move.getType() in userPokemon.getTypes:
        stab = 1.5

    power = move.getPower()
    level = userPokemon.getLevel()

    baseDamageParams = None
    damage = None
    attack = None
    defense = None

    if move.getCatagory == Enums.MoveCatagories.PHYSICAL:
        attack = userPokemon.getBattleStat(Enums.Stats.ATTACK)
        defense = userPokemon.getBattleStat(Enums.Stats.DEFENSE)

    if move.getCatagory == Enums.MoveCatagories.SPECIAL:
        attack = userPokemon.getBattleStat(Enums.Stats.SPATTACK)
        defense = userPokemon.getBattleStat(Enums.Stats.SPDEFENSE)

    if move.getCatagory != Enums.MoveCatagories.STATUS:
        baseDamageParams = damageParameters(
            power=power,
            attack=attack,
            defense=defense,
            crit=isCrit,
            level=level,
            type1=type1,
            type2=type2,
            stab=stab
            )

        damage = calculateDamage(damageParameters)

    moveEnum = move.getMove()

    match moveEnum:
        case Enums.Moves.ABSORB:
            enemyPokemon.damage(damage)
            userPokemon.heal(int(math.floor(damage/2)))

        case Enums.Moves.ACID:
            enemyPokemon.damage(damage)
            if percentChance(33):
                enemyPokemon.decreaseStatStage(stat=Enums.Stats.SPDEFENSE)

        case Enums.Moves.ACID_ARMOR:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE, num=2)

        case Enums.Moves.AGILITY:
            userPokemon.increaseStatStage(stat=Enums.Stats.SPEED, num=2)

        case Enums.Moves.AMNESIA:
            userPokemon.increaseStatStage(stat=Enums.Stats.SPDEFENSE, num=2)

        case Enums.Moves.AURORA_BEAM:
            enemyPokemon.damage(damage)
            if percentChance(10):
                enemyPokemon.decreaseStatStage(stat=Enums.Stats.ATTACK, num=1)

        case Enums.Moves.BARRAGE:
            pass # WIP

        case Enums.Moves.BARRIER:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE, num=2)

        case Enums.Moves.BIDE:
            pass # WIP

        case Enums.Moves.BIND:
            enemyPokemon.damage(damage)
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.TRAP,
                    duration=random.randint(4,5),
                    pokemon=enemyPokemon
                )
            )

        case Enums.Moves.BITE:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                if percentChance(30):
                    enemyPokemon.addStatusEffect(
                        StatusEffect(
                            effect=Enums.StatusEffects.FLINCH,
                            duration=1,
                            pokemon=enemyPokemon
                        )
                    )

        case Enums.Moves.BLIZZARD:
            enemyPokemon.damage(damage)
            if percentChance(10):
                enemyPokemon.addStatusEffect(
                    StatusEffect(
                        effect=Enums.StatusEffects.FREEZE,
                        duration=-1,
                        pokemon=enemyPokemon
                    )
                )

        case Enums.Moves.BODY_SLAM:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.MINIMIZE):
                enemyPokemon.damage(damage*2)
            else:
                enemyPokemon,damage(damage)
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                enemyPokemon.addStatusEffect(
                    StatusEffect(
                        effect=Enums.StatusEffects.PARALYSIS,
                        duration=-1,
                        pokemon=enemyPokemon
                    )
                )

        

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

    