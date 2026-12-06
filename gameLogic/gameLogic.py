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
            pokemon: Pokemon,
            duration: int=-1,
            wearoffPercent: int=0,
            endWhenOffField: bool=False
        ):

        self.effect = effect
        self.duration = duration
        self.pokemon = pokemon
        self.wearOffPercent = wearoffPercent
        self.endWhenOffField = endWhenOffField

    def getPokemon(self):
        return self.pokemon

    def getRemainingDuration(self):
        return self.duration

    def getEffect(self):
        return self.effect

    def leaveField(self):
        if self.endWhenOffField:
            self.endEffect()

    def enterField(self):
        if self.endWhenOffField:
            self.endEffect()

    def nextTurn(self):
        if self.duration>0:
            self.duration -= 1
            if percentChance(self.wearOffPercent):
                self.endEffect()
        else:
            if percentChance(self.wearOffPercent):
                self.endEffect()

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

        self.types: list[Enums.Types] = getPokemonTypes(pokemon)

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

    def resetDamageCounters(self):
        self.currentTurnPhysicalDamage = 0
        self.lastTurnPhysicalDamage = 0

        self.currentTurnSpecialDamage = 0
        self.lastTurnSpecialDamage = 0

        self.currentTurnStatusDamage = 0
        self.lastTurnStatusDamage = 0

        self.currentTurnTotalDamage = 0
        self.lastTurnTotalDamage = 0

    def updateLastAndCurrentDamage(self):
        self.lastTurnPhysicalDamage = self.currentTurnPhysicalDamage
        self.currentTurnPhysicalDamage = 0

        self.lastTurnSpecialDamage = self.currentTurnSpecialDamage
        self.currentTurnSpecialDamage = 0

        self.lastTurnStatusDamage = self.currentTurnStatusDamage
        self.currentTurnStatusDamage = 0

        self.lastTurnTotalDamage = self.currentTurnTotalDamage
        self.currentTurnTotalDamage = 0

    def switchIn(self):
        self.resetDamageCounters()

        for effect in self.statusEffects:
            effect.enterField()

    def switchOut(self):
        self.resetDamageCounters()

        for effect in self.statusEffects:
            effect.leaveField()

    def battleEnd(self):
        self.resetAllStats()

    def battleStart(self):
        self.resetAllStats()

    def changeToType(self, changeType: Enums.Types):
        self.types = [changeType]

    def changeToTypes(self, changeTypes: list[Enums.Types]):
        self.types = changeTypes

    def onFieldNextTurn(self):
        for effect in self.statusEffects:
            effect.nextTurn()

    def nextTurn(self):
        self.updateLastAndCurrentDamage()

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
        self.types = getPokemonTypes(self.pokemon)
        self.resetDamageCounters()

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
        return self.battleStats.get(stat)

    def percentChanceStatusEffect(self, percent: int, effect: StatusEffect):
        if percentChance(percent):
            self.addStatusEffect(effect)

    def percentChanceStageChange(self, percent: int, stat: Enums.Stats, stage: int):
        if percentChance(percent):
            if stage > 0:
                self.increaseStatStage(stat=stat, num=stage)
            if stage < 0:
                self.decreaseStatStage(stat=stat, num=-stage)

    def percentChanceStageIncrease(self, percent: int, stat: Enums.Stats, stage: int=1):
        self.percentChanceStageChange(percent=percent, stat=stat, stage=stage)

    def percentChanceStageDecrease(self, percent: int, stat: Enums.Stats, stage: int=1):
        self.percentChanceStageChange(percent=percent, stat=stat, stage=-stage)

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

    def damage(self, damage: Damage):
        intDamage = damage.getDamage()
        hp -= intDamage
        if damage.isPhysical():
            self.currentTurnPhysicalDamage += intDamage
        elif damage.isSpecial():
            self.currentTurnSpecialDamage += intDamage
        else:
            self.currentTurnStatusDamage += intDamage
        
        self.currentTurnTotalDamage += intDamage

    def heal(self, hp: int):
        self.hp += hp

    #Status Effects:
    def addStatusEffect(self, effect: StatusEffect) -> bool:
        if self.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
            match effect.getEffect():
                case Enums.StatusEffects.POISON:
                    return False
                case Enums.StatusEffects.BURN:
                    return False
                case Enums.StatusEffects.FREEZE:
                    return False
                case Enums.StatusEffects.FLINCH:
                    return False
                case Enums.StatusEffects.CONFUSION:
                    return False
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

    def hasStatusEffects(self, effects: list[Enums.StatusEffects]) -> bool:
        baseEffects = []
        for selfEffect in self.statusEffects:
            baseEffects.append(selfEffect.getEffect())
        doesItHaveEffect = False
        for effect in effects:
            if not (effect in baseEffects):
                doesItHaveEffect = True

        return doesItHaveEffect

    def hasType(self, type: Enums.Types) -> bool:
        if type in self.getTypes():
            return True
        return False

    def applyDefualtBurn(self):
        self.addStatusEffect(getDefualtBurn(self))

    def applyDefaultFlinch(self):
        self.addStatusEffect(getDefualtFlinch(self))

    def applyDefaultFreeze(self):
        self.addStatusEffect(getDefualtFreeze(self))

    def applyDefualtParalysis(self):
        self.addStatusEffect(getDefualtParalysis(self))

    def applyDefualtPoison(self):
        self.addStatusEffect(getDefualtPoison(self))

    def applyDefualtConfusion(self):
        self.addStatusEffect(getDefualtConfusion(self))

    def faint(self):
        pass # When the pokemon dies (well I guess they don't actually die)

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

def getDefualtFlinch(pokemon: Pokemon):
    return StatusEffect(
        effect=Enums.StatusEffects.FLINCH,
        duration=1,
        pokemon=pokemon
    )

def getDefualtParalysis(pokemon: Pokemon):
    return StatusEffect(
        effect=Enums.StatusEffects.PARALYSIS,
        pokemon=pokemon
    )

def getDefualtFreeze(pokemon: Pokemon):
    return StatusEffect(
        effect=Enums.StatusEffects.FREEZE,
        wearoffPercent=20,
        pokemon=pokemon
    )

def getDefualtPoison(pokemon: Pokemon):
    return StatusEffect(
        effect=Enums.StatusEffects.POISON,
        pokemon=pokemon
    )

def getDefualtBurn(pokemon: Pokemon):
    return StatusEffect(
        effect=Enums.StatusEffects.BURN,
        pokemon=pokemon
    )

def getDefualtConfusion(pokemon: Pokemon):
    return StatusEffect(
        effect=Enums.StatusEffects.CONFUSION,
        duration=random.randint(2,4),
        pokemon=pokemon
    )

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

def getPokemonTypes(pokemon: Enums.PokemonList) -> Enums.Types:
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

class Damage():
    def __init__(
            self,
            damage: int,
            typeOfDamage: Enums.MoveCatagories
        ):

        self.damage = damage
        self.typeOfDamage = typeOfDamage

    def isPhysical(self):
        if self.typeOfDamage == Enums.MoveCatagories.PHYSICAL:
            return True
        return False

    def isStatus(self):
        if self.typeOfDamage == Enums.MoveCatagories.STATUS:
            return True
        return False

    def isSpecial(self):
        if self.typeOfDamage == Enums.MoveCatagories.SPECIAL:
            return True
        return False

    def getDamage(self):
        return self.damage

    def getType(self):
        return self.typeOfDamage

    def changeDamage(self, damage: int):
        self.damage = damage

    def changeType(self, damageType: Enums.MoveCatagories):
        self.typeOfDamage = damageType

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
    if percent<1:
        return False
    if percent >= random.randint(1,100):
        return True
    else:
        return False

#Calculute the effect a move has
def pokemonMoveEffects(
        move: Move,
        enemyPokemon: Pokemon,
        userPokemon: Pokemon
    ):



    #MOVES TO BE IMPLEMENTED (That I don't have the infrasturcture to do right now):
    # -Maybe fix crit hits and focus energy 
    # -Bide (take damage then hit back with it)
    # -Barrage (multi hit)
    # -Bonemerang (multi hit)
    # -Commet Punch (multi hit)
    # -Double Kick (multi hit)
    # -Double Slap (multi hit)
    # -Fury Attack (multi hit)
    # -Fury Swipe (multi hit)
    # -Move Control for DIG (the status effect needs to be managed)
    # -Move Control for FLY (same as dig problem)
    # -Disable (track last moves)
    # -High jump kick (needs the miss penality)

    userPokemon.recalculateBattleStats()
    enemyPokemon.recalculateBattleStats()

    if userPokemon.hasStatusEffect(Enums.StatusEffects.CRIT_MULTI):
        critRateMulti = 4
    else:
        critRateMulti = 1

    criticalHitRatio = 1/24 * critRateMulti

    isCrit = False
    if (random.randrange(1,10000000)/10000000) <= criticalHitRatio:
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

    if move.getCatagory() == Enums.MoveCatagories.PHYSICAL:
        attack = userPokemon.getBattleStat(Enums.Stats.ATTACK)
        defense = userPokemon.getBattleStat(Enums.Stats.DEFENSE)

    if move.getCatagory() == Enums.MoveCatagories.SPECIAL:
        attack = userPokemon.getBattleStat(Enums.Stats.SPATTACK)
        defense = userPokemon.getBattleStat(Enums.Stats.SPDEFENSE)

    if attack != None and defense != None and power != None:
        if move.getCatagory() != Enums.MoveCatagories.STATUS:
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

            damage = Damage(damage=calculateDamage(baseDamageParams), typeOfDamage=move.getCatagory())

    moveEnum = move.getMove()

    match moveEnum:
        case Enums.Moves.ABSORB:
            enemyPokemon.damage(damage)
            userPokemon.heal(int(math.floor(damage.getDamage()/2)))

        case Enums.Moves.ACID:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStageDecrease(percent=33, stat=Enums.Stats.SPDEFENSE)

        case Enums.Moves.ACID_ARMOR:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE, num=2)

        case Enums.Moves.AGILITY:
            userPokemon.increaseStatStage(stat=Enums.Stats.SPEED, num=2)

        case Enums.Moves.AMNESIA:
            userPokemon.increaseStatStage(stat=Enums.Stats.SPDEFENSE, num=2)

        case Enums.Moves.AURORA_BEAM:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStageDecrease(percent=10, stat=Enums.Stats.ATTACK)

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
            enemyPokemon.percentChanceStatusEffect(percent=30, effect=getDefualtFlinch(enemyPokemon))


        case Enums.Moves.BLIZZARD:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(percent=10, effect=getDefualtFreeze(enemyPokemon))

        case Enums.Moves.BODY_SLAM:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.MINIMIZE):
                enemyPokemon.damage(Damage(damage=damage.getDamage()/2, typeOfDamage=damage.getType()))
            else:
                enemyPokemon,damage(damage)
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                    enemyPokemon.addStatusEffect(getDefualtParalysis(enemyPokemon))

        case Enums.Moves.BONE_CLUB:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(percent=10, effect=getDefualtFlinch(enemyPokemon))


        case Enums.Moves.BONEMERANG:
            pass # WIP

        case Enums.Moves.BUBBLE:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStageDecrease(percent=10, stat=Enums.Stats.SPEED)

        case Enums.Moves.BUBBLE_BEAM:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStageDecrease(percent=10, stat=Enums.Stats.SPEED)

        case Enums.Moves.CLAMP:
            enemyPokemon.damage(damage)
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.TRAP,
                    duration=random.randint(4,5),
                    pokemon=enemyPokemon
                )
            )

        case Enums.Moves.COMET_PUNCH:
            pass # WIP

        case Enums.Moves.CONFUSE_RAY:
            enemyPokemon.addStatusEffect(getDefualtConfusion(enemyPokemon))

        case Enums.Moves.CONFUSION:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(percent=10, effect=getDefualtConfusion(enemyPokemon))

        case Enums.Moves.CONSTRICT:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStageDecrease(percent=10, stat=Enums.Stats.SPEED)

        case Enums.Moves.CONVERSION:
            userPokemon.changeToTypes(list(enemyPokemon.getTypes()))

        case Enums.Moves.COUNTER:
            if userPokemon.currentTurnPhysicalDamage != 0:
                enemyPokemon.damage(userPokemon.currentTurnPhysicalDamage * 2)
        
        case Enums.Moves.CRABHAMMER:
            criticalHitRatio = 1/8 * critRateMulti

            isCrit = False
            if (random.randrange(0,10000000)/10000000) <= criticalHitRatio:
                isCrit = True

            enemyPokemon.damage(
                Damage(
                    damage=calculateDamage(
                        damageParameters(
                            power=power, attack=attack, defense=defense, crit=isCrit,
                            level=level, type1=type1, type2=type2, stab=stab
                        )
                    ),
                    typeOfDamage=move.getCatagory()
                )
            )

        case Enums.Moves.CUT:
            enemyPokemon.damage(damage)

        case Enums.Moves.DEFENSE_CURL:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE)

        case Enums.Moves.DIG:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.DIG,
                    duration=2,
                    pokemon=userPokemon
                )
            )

        case Enums.Moves.DISABLE:
            pass # WIP

        case Enums.Moves.DIZZY_PUNCH:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(percent=20, effect=getDefualtConfusion(enemyPokemon))

        case Enums.Moves.DOUBLE_KICK:
            pass # WIP

        case Enums.Moves.DOUBLE_SLAP:
            pass # WIP

        case Enums.Moves.DOUBLE_TEAM:
            userPokemon.increaseStatStage(stat=Enums.Stats.EVASIVENESS)

        case Enums.Moves.DOUBLE_EDGE:
            enemyPokemon.damage(damage)
            userPokemon.damage(Damage(damage.getDamage()/3, Enums.MoveCatagories.STATUS))

        case Enums.Moves.DRAGON_RAGE:
            enemyPokemon.damage(Damage(40, Enums.MoveCatagories.SPECIAL))

        case Enums.Moves.DREAM_EATER:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.SLEEP):
                enemyPokemon.damage(damage)
                userPokemon.heal(damage/2)

        case Enums.Moves.DRILL_PECK:
            enemyPokemon.damage(damage)

        case Enums.Moves.EARTHQUAKE:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.DIG):
                enemyPokemon.damage(Damage(damage=damage.getDamage()*2,typeOfDamage=damage.getType()))
            else:
                enemyPokemon.damage(damage)

        case Enums.Moves.EGG_BOMB:
            enemyPokemon.damage(damage)

        case Enums.Moves.EMBER:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(percent=10, effect=getDefualtBurn(enemyPokemon))

        case Enums.Moves.EXPLOSION:
            enemyPokemon.damage(damage)
            userPokemon.faint()

        case Enums.Moves.FIRE_BLAST:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.FIRE):
                enemyPokemon.percentChanceStatusEffect(percent=10, effect=getDefualtBurn(enemyPokemon))

        case Enums.Moves.FIRE_PUNCH:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.FIRE):
                enemyPokemon.percentChanceStatusEffect(percent=10, effect=getDefualtBurn(enemyPokemon))

        case Enums.Moves.FIRE_SPIN:
            enemyPokemon.damage(damage)
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.TRAP,
                    duration=random.randint(4,5),
                    pokemon=enemyPokemon
                )
            )

        case Enums.Moves.FISSURE:
            enemyPokemon.faint()

        case Enums.Moves.FLAMETHROWER:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.FIRE):
                enemyPokemon.percentChanceStatusEffect(percent=10, effect=getDefualtBurn(enemyPokemon))

        case Enums.Moves.FLASH:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.ACCURACY)

        case Enums.Moves.FLY:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.FLY,
                    duration=2,
                    pokemon=userPokemon
                )
            )

        case Enums.Moves.FOCUS_ENERGY:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.CRIT_MULTI,
                    endWhenOffField=True,
                    pokemon=userPokemon
                )
            )

        case Enums.Moves.FURY_ATTACK:
            pass # WIP

        case Enums.Moves.FURY_SWIPES:
            pass # WIP

        case Enums.Moves.GLARE:
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                    enemyPokemon.applyDefualtParalysis()

        case Enums.Moves.GROWL:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.ATTACK)

        case Enums.Moves.GROWTH:
            userPokemon.increaseStatStage(stat=Enums.Stats.ATTACK)
            userPokemon.increaseStatStage(stat=Enums.Stats.SPATTACK)

        case Enums.Moves.GUILLOTINE:
            enemyPokemon.faint()

        case Enums.Moves.GUST:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.FLY):
                enemyPokemon.damage(Damage(damage.getDamage()*2,damage.getType()))
            elif enemyPokemon.hasStatusEffect(Enums.StatusEffects.BOUNCE):
                enemyPokemon.damage(Damage(damage.getDamage()*2,damage.getType()))
            elif enemyPokemon.hasStatusEffect(Enums.StatusEffects.SKY_DROP):
                enemyPokemon.damage(Damage(damage.getDamage()*2,damage.getType()))
            else:
                enemyPokemon.damage(damage)

        case Enums.Moves.HARDEN:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE)

        case Enums.Moves.HAZE:
            userPokemon.resetStatStages()

        case Enums.Moves.HEADBUTT:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(percent=30, effect=getDefualtFlinch(enemyPokemon))

        case Enums.Moves.HIGH_JUMP_KICK:
            enemyPokemon.damage(damage)

        case Enums.Moves.HORN_ATTACK:
            enemyPokemon.damage(damage)

        case Enums.Moves.HORN_DRILL:
            enemyPokemon.faint()

        case Enums.Moves.HYDRO_PUMP:
            enemyPokemon.damage(damage)

        case Enums.Moves.HYPER_BEAM:
            enemyPokemon.damage(damage)
            userPokemon.addStatusEffect(StatusEffect(
                effect=Enums.StatusEffects.RECHARGE,
                endWhenOffField=True,
                duration=2,
                pokemon=userPokemon
            ))

        case Enums.Moves.HYPER_FANG:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(percent=10, effect=getDefualtFlinch())

        case Enums.Moves.HYPNOSIS:
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                enemyPokemon.percentChanceStatusEffect(StatusEffect(
                    effect=Enums.StatusEffects.SLEEP,
                    duration=random.randint(2,4),
                    pokemon=enemyPokemon
                ))

        


        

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

    