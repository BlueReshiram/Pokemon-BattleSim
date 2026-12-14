from __future__ import annotations
from gameLogic import Enums
from gameObjects import ui
import os, math, random, sys, time

# VARIBLES
pokemonBaseStats = {}
pokemonTypes = {}
pokemonMoves = {}
currentField: Field = None


typeMatchupRefrence = {
    Enums.Types.NORMAL : 0,
    Enums.Types.FIRE : 1,
    Enums.Types.WATER : 2,
    Enums.Types.ELECTRIC : 3,
    Enums.Types.GRASS : 4,
    Enums.Types.ICE : 5,
    Enums.Types.FIGHTING : 6,
    Enums.Types.POISON : 7,
    Enums.Types.GROUND : 8,
    Enums.Types.FLYING : 9,
    Enums.Types.PSYCHIC : 10,
    Enums.Types.BUG : 11,
    Enums.Types.ROCK : 12,
    Enums.Types.GHOST : 13,
    Enums.Types.DRAGON : 14
}

typeMatchups = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.5, 0, 1], # Normal
    [1, 0.5, 0.5, 1, 2, 2, 1, 1, 1, 1, 1, 2, 0.5, 1, 0.5], # Fire
    [1, 2, 0.5, 1, 0.5, 1, 1, 1, 2, 1, 1, 1, 2, 1, 0.5], # Water
    [1, 1, 2, 0.5, 0.5, 1, 1, 1, 0, 2, 1, 1, 1, 1, 0.5], # Electric
    [1, 0.5, 2, 1, 0.5, 1, 1, 0.5, 2, 0.5, 1, 0.5, 2, 1, 0.5], # Grass
    [1, 1, 0.5, 1, 2, 0.5, 1, 1, 2, 2, 1, 1, 1, 1, 2], # Ice
    [2, 1, 1, 1, 1, 2, 1, 0.5, 1, 0.5, 0.5, 0.5, 2, 0, 1], # Fighting
    [1, 1, 1, 1, 2, 1, 1, 0.5, 0.5, 1, 1, 2, 0.5, 0.5, 1], # Poison
    [1, 2, 1, 2, 0.5, 1, 1, 2, 1, 0, 1, 0.5, 2, 1, 1], # Ground
    [1, 1, 1, 0.5, 2, 1, 2, 1, 1, 1, 1, 2, 0.5, 1, 1], # Flying
    [1, 1, 1, 1, 1, 1, 2, 2, 1, 1, 0.5, 1, 1, 1, 1], # Psychic
    [1, 0.5, 1, 1, 2, 1, 0.5, 2, 1, 0.5, 2, 1, 1, 1, 1], # Bug
    [1, 2, 1, 1, 1, 2, 0.5, 1, 0.5, 2, 1, 2, 1, 1, 1], # Rock
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 2, 1], # Ghost
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2], # Dragon
]

# Class for pokemon moves
class Move:
    def __init__(
        self, move: Enums.Moves, PP: int = None, power: int = None, priority: int = 0
    ):
        self.move = move
        self.maxPP = getDefualtMovePP(move)
        if PP == None:
            self.pp = self.maxPP
        else:
            if PP <= self.maxPP and PP >= 0:
                self.pp = PP
            else:
                self.pp = self.maxPP
        self.accuracy = getDefualtMoveAccuracy(move)
        self.effect = getDefautlMoveEffect(move)
        self.catagory = getDefualtMoveCatagory(move)
        self.type = getDefualtMoveType(move)
        if power == None:
            self.power = getDefualtMovePower(move)
        else:
            self.power = power
        self.canUse = True

        if move == Enums.Moves.QUICK_ATTACK:
            self.priority = 1
        elif move == Enums.Moves.COUNTER:
            self.priority = -1
        else:
            self.priority = priority

    def getPriority(self):
        return self.priority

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
        return self.power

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


# Moveset class
class MoveSet:
    def __init__(self, move1: Move, move2: Move, move3: Move, move4: Move):
        self.moves = [move1, move2, move3, move4]

    def validMoveIndex(self, index: int) -> bool:
        if index < 0:
            return False
        if index > 3:
            return False
        return True

    def invalidMoveIndex(self, index: int) -> bool:
        if index < 0:
            return True
        if index > 3:
            return True
        return False

    def getMove(self, num: int = 0) -> Move:
        if self.validMoveIndex(num):
            return self.moves[num]
        return None

    def getMoves(self) -> list[Move]:
        return self.moves

    def getBaseMoves(self) -> list[Enums.Moves]:
        baseMoves = []
        for move in self.getMoves():
            baseMoves.append(move.getMove())
        return baseMoves

    def getMoveNames(self) -> list[str]:
        baseMoveNames = []
        for move in self.getMoves():
            baseMoveNames.append(move.getMove().value)
        return baseMoveNames

    def changeMove(self, index: int, move: Move) -> bool:
        if self.validMoveIndex(index):
            self.moves[index] = move
            return True
        return False


class StatusEffect:
    def __init__(
        self,
        effect: Enums.StatusEffects,
        pokemon: Pokemon,
        duration: int = -1,
        wearoffPercent: int = 0,
        endWhenOffField: bool = False,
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
        if self.duration > 0:
            self.duration -= 1
            if percentChance(self.wearOffPercent):
                self.endEffect()
        else:
            if percentChance(self.wearOffPercent):
                self.endEffect()

        if self.duration == 0:
            self.endEffect()

    def endEffect(self):
        self.pokemon.removeStatusEffect(self.getEffect())

    def applyEffect(self):
        pass


# Class for each pokemon
class Pokemon:
    def __init__(self, pokemon: Enums.PokemonList, level: int, moveset: MoveSet):

        self.statusEffects: list[StatusEffect] = []

        self.pokemon: Enums.PokemonList = pokemon
        self.moveset: MoveSet = moveset
        self.level: int = level

        self.fainted = False

        self.substitute = None

        self.name = str(pokemon.name)[0] + "".join(list(str(pokemon.name).lower())[1:])

        # Special Cases
        if pokemon == Enums.PokemonList.NIDORAN_F_:
            self.name = "Nidoran F"
        if pokemon == Enums.PokemonList.NIDORAN_M_:
            self.name = "Nidoran M"
        if pokemon == Enums.PokemonList.MR_MIME:
            self.name = "Mr Mime"

        self.types: list[Enums.Types] = getPokemonTypes(pokemon)

        self.baseStats = {
            Enums.Stats.HP: getBaseHPStat(pokemon),
            Enums.Stats.ATTACK: getBaseAttackStat(pokemon),
            Enums.Stats.DEFENSE: getBaseDefenseStat(pokemon),
            Enums.Stats.SPEED: getBaseSpeedStat(pokemon),
            Enums.Stats.SPATTACK: getBaseSPAttackStat(pokemon),
            Enums.Stats.SPDEFENSE: getBaseSPDefenseStat(pokemon),
        }

        self.resetStatStages()

        self.recalculateStats()

        self.recalculateBattleStats()

        self.hp = self.getStat(Enums.Stats.HP)

    def getMoveset(self):
        return self.moveset

    def getMoves(self):
        return self.getMoveset().getMoves()

    def ableToSwitch(self) -> bool:
        trappedStatusEffects = [
            Enums.StatusEffects.CHARGING_MOVE,
            Enums.StatusEffects.TRAP,
            Enums.StatusEffects.RECHARGE,
            Enums.StatusEffects.FLY,
            Enums.StatusEffects.DIG,
            Enums.StatusEffects.SKY_DROP,
        ]

        for effect in trappedStatusEffects:
            if self.hasStatusEffect(effect):
                return False

        return True

    def applyStatusEffects(self):
        if self.isFainted():
            return None
        for effect in self.getStatusEffects():
            effect.applyEffect()

    def getName(self) -> str:
        return self.name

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

        self.removeSubstitute()

    def switchOut(self):
        self.resetDamageCounters()

        for effect in self.statusEffects:
            effect.leaveField()

        self.removeSubstitute()

    def isFainted(self):
        return self.fainted

    def isAlive(self):
        return not self.fainted

    def battleEnd(self):
        self.resetAllStats()

    def battleStart(self):
        self.resetAllStats()
        self.fainted = False

    def changeToType(self, changeType: Enums.Types):
        self.types = [changeType]

    def changeToTypes(self, changeTypes: list[Enums.Types]):
        self.types = changeTypes

    def onFieldNextTurn(self):
        for effect in self.statusEffects:
            effect.nextTurn()

    def nextTurn(self):
        self.updateLastAndCurrentDamage()

    def calculateBattleStat(self, stage: int, stat: int):
        if stage > 0:
            return float(stat * ((2 + stage) / 2))
        elif stage < 0:
            return float(stat * (2 / (2 + (-stage))))
        else:
            return stat

    def calculateBattleAAEStat(self, stage: int):
        if stage > 0:
            return float((3 + stage) / 3)
        elif stage < 0:
            return float(3 / (3 + (-stage)))
        else:
            return 1.0

    def calculateStat(self, baseStat, level):
        return int(((((baseStat * 2) + 46) * level) / 100) + 5)

    def recalculateBattleStats(self):
        self.battleStats = {
            Enums.Stats.ATTACK: self.calculateBattleStat(
                self.getStage(Enums.Stats.ATTACK), self.getStat(Enums.Stats.ATTACK)
            ),
            Enums.Stats.DEFENSE: self.calculateBattleStat(
                self.getStage(Enums.Stats.DEFENSE), self.getStat(Enums.Stats.DEFENSE)
            ),
            Enums.Stats.SPEED: self.calculateBattleStat(
                self.getStage(Enums.Stats.SPEED), self.getStat(Enums.Stats.SPEED)
            ),
            Enums.Stats.SPATTACK: self.calculateBattleStat(
                self.getStage(Enums.Stats.SPATTACK), self.getStat(Enums.Stats.SPATTACK)
            ),
            Enums.Stats.SPDEFENSE: self.calculateBattleStat(
                self.getStage(Enums.Stats.SPDEFENSE),
                self.getStat(Enums.Stats.SPDEFENSE),
            ),
            Enums.Stats.ACCURACY: self.calculateBattleAAEStat(
                self.getStage(Enums.Stats.ACCURACY)
            ),
            Enums.Stats.EVASIVENESS: self.calculateBattleAAEStat(
                -self.getStage(Enums.Stats.EVASIVENESS)
            ),
        }

    def recalculateStats(self):
        self.stats = {
            Enums.Stats.HP: self.calculateStat(
                getBaseHPStat(self.getPokemon()), self.getLevel()
            ),
            Enums.Stats.ATTACK: self.calculateStat(
                getBaseAttackStat(self.getPokemon()), self.getLevel()
            ),
            Enums.Stats.DEFENSE: self.calculateStat(
                getBaseDefenseStat(self.getPokemon()), self.getLevel()
            ),
            Enums.Stats.SPEED: self.calculateStat(
                getBaseSpeedStat(self.getPokemon()), self.getLevel()
            ),
            Enums.Stats.SPATTACK: self.calculateStat(
                getBaseSPAttackStat(self.getPokemon()), self.getLevel()
            ),
            Enums.Stats.SPDEFENSE: self.calculateStat(
                getBaseSPDefenseStat(self.getPokemon()), self.getLevel()
            ),
        }

    def resetStatStages(self):
        self.statStages = {
            Enums.Stats.ATTACK: 0,
            Enums.Stats.DEFENSE: 0,
            Enums.Stats.SPEED: 0,
            Enums.Stats.SPATTACK: 0,
            Enums.Stats.SPDEFENSE: 0,
            Enums.Stats.ACCURACY: 0,
            Enums.Stats.EVASIVENESS: 0,
        }

    def resetAllStats(self):
        self.types = getPokemonTypes(self.pokemon)
        self.resetDamageCounters()
        self.resetStatStages()
        self.recalculateStats()
        self.recalculateBattleStats()
        self.resetStatusEffects()

    def resetStatusEffects(self):
        self.statusEffects.clear()

    def getLevel(self) -> int:
        return self.level

    def levelUp(self):
        self.level += 1
        self.resetAllStats()

    def getPokemon(self):
        return self.pokemon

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

    def percentChanceStageIncrease(
        self, percent: int, stat: Enums.Stats, stage: int = 1
    ):
        self.percentChanceStageChange(percent=percent, stat=stat, stage=stage)

    def percentChanceStageDecrease(
        self, percent: int, stat: Enums.Stats, stage: int = 1
    ):
        self.percentChanceStageChange(percent=percent, stat=stat, stage=-stage)

    # Stages:
    def getStage(self, stat: Enums.Stats):
        return self.statStages.get(stat)

    def increaseStatStage(self, stat: Enums.Stats, num: int = 1) -> bool:
        if self.getStage(stat) + num <= 6 and self.getStage(stat) + num >= -6:
            if abs(num) == 1:
                currentLogger.textDisplay(
                    self.getName()
                    + "'s "
                    + stat.value
                    + " increased by "
                    + str(num)
                    + " stage"
                )
            else:
                currentLogger.textDisplay(
                    self.getName()
                    + "'s "
                    + stat.value
                    + " increased by "
                    + str(num)
                    + " stages"
                )
            self.statStages[stat] += num
            return True
        else:
            if self.getStage(stat) - num < 0:
                currentLogger.textDisplay(
                    self.getName() + "'s " + stat.value + " stage is at -6"
                )
                self.statStages[stat] = -6
            else:
                currentLogger.textDisplay(
                    self.getName() + "'s " + stat.value + " stage is at 6"
                )
                self.statStages[stat] = 6
            return False

    def decreaseStatStage(self, stat: Enums.Stats, num: int = 1) -> bool:
        if self.getStage(stat) - num <= 6 and self.getStage(stat) - num >= -6:
            if abs(num) == 1:
                currentLogger.textDisplay(
                    self.getName()
                    + "'s "
                    + stat.value
                    + " decreased by "
                    + str(num)
                    + " stage"
                )
            else:
                currentLogger.textDisplay(
                    self.getName()
                    + "'s "
                    + stat.value
                    + " decreased by "
                    + str(num)
                    + " stages"
                )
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

    # Reset Pokemon's HP
    def resetHP(self):
        self.hp = self.getStat(Enums.Stats.HP)

    def getHP(self):
        return self.hp

    def getHPPercent(self):
        currentHP = self.getHP()
        maxHP = self.getStat(Enums.Stats.HP)
        if maxHP <= 0 or currentHP <= 0:
            return 0.0
        return currentHP / maxHP

    def getSubstitute(self):
        return self.substitute

    def hasSubstitute(self):
        if self.substitute == None:
            return False
        return True

    def createSubstitute(self):
        fourthHP = self.getStat(Enums.Stats.HP) / 4
        if self.hp > fourthHP:
            if not self.hasSubstitute():
                self.damage(Damage(fourthHP, Enums.MoveCatagories.SPECIAL))
                self.addStatusEffect(
                    StatusEffect(
                        effect=Enums.StatusEffects.SUBSTITUTE,
                        pokemon=self,
                        endWhenOffField=True,
                    )
                )
                self.substitute = Substitute(pokemon=self, health=fourthHP)
                return True

        return False

    def setSubstitute(self, substitute: Substitute):
        self.substitute = substitute
        self.addStatusEffect(
            StatusEffect(
                effect=Enums.StatusEffects.SUBSTITUTE,
                pokemon=self,
                endWhenOffField=True,
            )
        )

    def removeSubstitute(self):
        self.substitute = None
        self.removeStatusEffect(Enums.StatusEffects.SUBSTITUTE)

    def damage(self, damage: Damage):
        if self.hp <= 0:
            return None
        if damage == None:
            return False
        intDamage = damage.getDamage()
        self.hp -= intDamage

        if self.hp < 0:
            intDamage += self.hp
            self.hp = 0

        currentLogger.textDisplay(
            self.getName().upper() + " took " + str(intDamage) + " damage", damage=True
        )

        currentLogger.textDisplay(
            self.getName().upper() + " has " + str(self.getHP()) + " HP remaining", damage=True
        )

        if damage.isPhysical():
            self.currentTurnPhysicalDamage += intDamage
        elif damage.isSpecial():
            self.currentTurnSpecialDamage += intDamage
        else:
            self.currentTurnStatusDamage += intDamage

        self.currentTurnTotalDamage += intDamage

        if self.hp <= 0:
            self.faint()

        return True

    def damageWithList(self, damage: list[Damage]):
        for d in damage:
            self.damage(d)

    def heal(self, hp: int):
        self.hp += hp
        if self.hp > self.getStat(Enums.Stats.HP):
            self.hp = self.getStat(Enums.Stats.HP)

    # Status Effects:
    def addStatusEffect(self, effect: StatusEffect) -> bool:
        if self.isFainted():
            return None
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
        match effect.getEffect():
            case Enums.StatusEffects.POISON:
                if self.hasType(Enums.Types.POISON):
                    return False
            case Enums.StatusEffects.BURN:
                if self.hasType(Enums.Types.FIRE):
                    return False
            case Enums.StatusEffects.FREEZE:
                if self.hasType(Enums.Types.ICE):
                    return False
            case Enums.StatusEffects.PARALYSIS:
                if self.hasType(Enums.Types.ELECTRIC):
                    return False
        if not (effect.getEffect() in self.getBaseStatusEffects()):
            if effect.getEffect().value != "temp":
                currentLogger.textDisplay(
                    self.getName()
                    + " caught the: "
                    + effect.getEffect().value
                    + " status effect"
                )
            self.statusEffects.append(effect)
            return True
        self.statusEffects[self.getBaseStatusEffects().index(effect.getEffect())] = (
            effect
        )
        return False

    def removeStatusEffect(self, effect: Enums.StatusEffects) -> bool:
        if effect in self.getBaseStatusEffects():
            self.statusEffects.pop(self.getBaseStatusEffects().index(effect))
            return True
        return False

    def clearStatusEffects(self):
        self.statusEffects.clear()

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
        doesItHaveEffects = True
        for effect in effects:
            if not (effect in baseEffects):
                doesItHaveEffects = False

        return doesItHaveEffects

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

    def applyDefualtCharge(self, duration: int):
        self.addStatusEffect(
            StatusEffect(
                effect=Enums.StatusEffects.CHARGING_MOVE,
                duration=duration,
                pokemon=self,
            )
        )

    def faint(self):
        currentLogger.textDisplay("Pokemon " + self.getName() + " fainted.")
        self.fainted = True
        self.resetAllStats()
        pass  # When the pokemon dies (well I guess they don't actually die)


class PokemonTeam:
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
        nones = 0
        for pokemon in pokemons:
            if pokemon == None:
                nones += 1

        for i in range(nones):
            pokemons.remove(None)

        self.pokemons = pokemons

        if len(self.pokemons) > 0:
            self.currentPokemon = self.pokemons[0]
        else:
            self.currentPokemon = None

    def getAlivePokemon(self) -> list[Pokemon]:
        alivePokemon = []
        for pokemon in self.getPokemons():
            if pokemon.isAlive():
                alivePokemon.append(pokemon)

        return alivePokemon

    def setCurrentPokemon(self, currentPokemon: Pokemon):
        self.currentPokemon = currentPokemon

    def getCurrentPokemon(self) -> Pokemon:
        return self.currentPokemon

    def removePokemon(self, pokemon: Pokemon):
        if pokemon in self.pokemons:
            self.pokemons.remove(pokemon)
            return True
        return False

    def popPokemon(self, index: int) -> bool:
        if index < len(self.pokemons):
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

    def addPokemon(self, pokemon: Pokemon):
        if len(self.pokemons) < 6:
            self.pokemons.append(pokemon)

            if len(self.pokemons) == 1:
                self.setCurrentPokemon(pokemon)
            return True
        return False

    def nextTurn(self):
        for pokemon in self.getPokemons():
            pokemon.nextTurn()
        self.getCurrentPokemon().onFieldNextTurn()


def getDefualtFlinch(pokemon: Pokemon):
    return StatusEffect(effect=Enums.StatusEffects.FLINCH, duration=1, pokemon=pokemon)


def getDefualtParalysis(pokemon: Pokemon):
    return StatusEffect(effect=Enums.StatusEffects.PARALYSIS, pokemon=pokemon)


def getDefualtFreeze(pokemon: Pokemon):
    return StatusEffect(
        effect=Enums.StatusEffects.FREEZE, wearoffPercent=20, pokemon=pokemon
    )


def getDefualtPoison(pokemon: Pokemon):
    return StatusEffect(effect=Enums.StatusEffects.POISON, pokemon=pokemon)


def getDefualtBurn(pokemon: Pokemon):
    return StatusEffect(effect=Enums.StatusEffects.BURN, pokemon=pokemon)


def getDefualtConfusion(pokemon: Pokemon):
    return StatusEffect(
        effect=Enums.StatusEffects.CONFUSION,
        duration=random.randint(2, 4),
        pokemon=pokemon,
    )


def getDefualtMovePP(move: Enums.Moves):
    return pokemonMoves.get(move).get("PP")


def getDefualtMoveCatagory(move: Enums.Moves):
    return pokemonMoves.get(move).get("Category")


def getDefualtMoveType(move: Enums.Moves):
    return pokemonMoves.get(move).get("Type")


def getDefautlMoveEffect(move: Enums.Moves):
    return pokemonMoves.get(move).get("Effect")


def getDefualtMoveAccuracy(move: Enums.Moves):
    accuracy = pokemonMoves.get(move).get("Accuracy")
    if accuracy < 0:
        return None
    return accuracy


def getDefualtMovePower(move: Enums.Moves):
    power = int(pokemonMoves.get(move).get("Power"))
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


# Load the pokemon constants
def loadConstants():
    global pokemonBaseStats, pokemonTypes, pokemonMoves, projectDir, pokemonDir

    # File Directories
    projectDir = os.getcwd() + "/"
    pokemonDir = projectDir + "gameObjects/pokemon/"
    constantsDir = projectDir + "constants/"
    pokemonBaseStatsFileName = "pokemonBaseStats.txt"
    pokmeonTypesFileName = "pokemonTypes.txt"
    pokemonMovesFileName = "pokemonMoves.txt"

    # Constant Varibles
    pokemonBaseStats = {}
    pokemonTypes = {}
    pokemonMoves = {}

    # Gets the pokemon stats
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

    # Gets the pokemon types
    with open(constantsDir + pokmeonTypesFileName, "r") as file:
        for line in file:
            newLine = line.split(":")
            pokemon = Enums.PokemonList[newLine[0].strip("\n")]
            types = newLine[1].split(",")
            for index, type in enumerate(types):
                types[index] = Enums.Types[type.strip("\n").upper()]

            pokemonTypes[pokemon] = types

    # Gets the pokemon moves
    with open(constantsDir + pokemonMovesFileName, "r") as file:
        for line in file:
            newLine = line.strip("\n").split(":")
            move = Enums.Moves[newLine[0].strip("\n")]
            moveData = {}
            for catagory in newLine[1].strip("\n").split(","):
                fullCat = catagory.split("*")
                cat = fullCat[0]
                val = fullCat[1].replace(";", ",")
                if val.lower() in Enums.pokemonTypes:
                    val = Enums.Types[val.upper()]
                elif val.strip("-").isnumeric():
                    val = int(val)
                elif (
                    val == Enums.MoveCatagories.PHYSICAL.value
                    or val == Enums.MoveCatagories.SPECIAL.value
                    or val == Enums.MoveCatagories.STATUS.value
                ):
                    val = Enums.MoveCatagories[val.upper()]
                moveData[cat] = val

            pokemonMoves[move] = moveData


class MessageLogger:
    def __init__(self):
        self.displayLogs = []

        self.userPokemonMoveFaluire = []
        self.enemyPokemonMoveFaluire = []

        self.userPokemonLogs = []
        self.enemyPokemonLogs = []

        self.userPokemonMoveUsed = []
        self.enemyPokemonMoveUsed = []

        self.userTurn = False

    def addMoveUsed(self, move: Enums.Moves, byUserPokemon: bool):
        if byUserPokemon:
            self.userPokemonMoveUsed.append(move)
            self.textDisplay("User used move: " + move.value)
        else:
            self.enemyPokemonMoveUsed.append(move)
            self.textDisplay("Enemy used move: " + move.value)

    def addMoveFailureReason(
        self, moveFailureReason: Enums.MoveFailureReasons, byUserPokemon: bool
    ):
        if byUserPokemon:
            self.userPokemonMoveFaluire.append(moveFailureReason)
            self.textDisplay("Move failed do to: " + moveFailureReason.value)
        else:
            self.enemyPokemonMoveFaluire.append(moveFailureReason)
            self.textDisplay("Move failed do to: " + moveFailureReason.value)

    def clearAllLogs(self):
        self.userPokemonMoveFaluire.clear()
        self.enemyPokemonMoveFaluire.clear()

        self.displayLogs.clear()

        self.userPokemonLogs.clear()
        self.enemyPokemonLogs.clear()

        self.userPokemonMoveUsed.clear()
        self.enemyPokemonMoveUsed.clear()

    def nextTurn(self):
        self.clearAllLogs()
        self.textDisplay("Start")

    def textDisplay(self, val: str, damage: bool = False):
        if damage == True:
            if self.isUserTurn():
                self.displayLogs.append("Enemy " + val)
                return True
            elif self.isEnemyTurn():
                self.displayLogs.append("User " + val)
                return True
        else:
            self.displayLogs.append(val)
            return True

        self.displayLogs.append(val)
        return False

    def isUserTurn(self):
        return self.userTurn

    def isEnemyTurn(self):
        return not self.userTurn

    def setUserTurn(self):
        self.userTurn = True

    def setEnemyTurn(self):
        self.userTurn = False

    def getDisplayLogs(self):
        return self.displayLogs

    def printDisplayLogs(self):
        print("---------------------------")
        print("NEXT TURN: ")
        print("")
        for log in self.getDisplayLogs():
            print("LOG: " + log)

        print("---------------------------\n")

    def takeALog(self):
        if len(self.displayLogs) == 0:
            return None
        logVal = self.displayLogs[0]
        self.displayLogs.pop(0)
        return logVal

    def logsLeft(self):
        return len(self.displayLogs)


class Substitute:
    def __init__(self, pokemon: Pokemon, health: int):
        self.health = health
        self.maxHealth = health
        self.pokemon = pokemon

    def getPokemon(self):
        return self.pokemon

    def getHealth(self):
        return self.health

    def damage(self, damage: Damage):
        self.health -= damage.getDamage()
        if self.getHealth() <= 0:
            self.faint()

    def faint(self):
        self.pokemon.removeSubstitute()


class MoveReturnInfo:
    def __init__(self, missed: bool = False, failed: bool = False):
        self.failed = failed
        self.missed = missed

        if (failed != True) and (missed != True):
            self.success = True
        else:
            self.success = False

    def isSuccess(self) -> bool:
        return self.success

    def isMissed(self) -> bool:
        return self.missed

    def isFailed(self) -> bool:
        return self.failed


class damageParameters:
    def __init__(
        self,
        power: int,
        attack: int,
        defense: int,
        crit: bool,
        level: int,
        type1: float,
        type2: float,
        stab: float,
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


class Damage:
    def __init__(self, damage: int, typeOfDamage: Enums.MoveCatagories):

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
    val1 = math.floor(((2 * inputs.level * inputs.crit) / 5) + 2)
    val2 = math.floor((val1 * inputs.power * inputs.attack) / inputs.defense)
    val3 = math.floor(val2 / 50)
    if val3 > 997:
        val3 = 997
    val4 = math.floor((val3 + 2) * inputs.stab)
    val5 = math.floor(val4 * inputs.type1)
    val6 = val5 * inputs.type2
    if val6 != 1:
        val7 = math.floor(val6 * (random.randint(217, 255) / 255))
    else:
        val7 = math.floor(val6)

    return int(val7)


def percentChance(percent: int):
    RANGE = 100
    if percent <= 0:
        return False
    if percent >= random.randrange(1, (100 * RANGE)) / RANGE:
        return True
    else:
        return False


def calculateTypeMatchup(moveType: Enums.Types, defenderType: Enums.Types):
    rowIndex = typeMatchupRefrence.get(moveType)
    colIndex = typeMatchupRefrence.get(defenderType)
    return typeMatchups[rowIndex][colIndex]


def launchMultimoveAttack(
    move: Move, enemyPokemon: Pokemon, userPokemon: Pokemon, critRatio: float = 1 / 24
):

    basePower = move.getPower()

    randNum = random.randint(1, 8)

    hits = 0
    if randNum <= 2:
        hits = randNum
    elif randNum <= 5:
        hits = 3
    else:
        hits = 4

    powers = []
    for i in range(hits + 1):
        powers.append(basePower * (i + 1))
    powers.pop(0)

    damages = []
    for power in powers:
        damageTotal = 0
        for damage in damages:
            damageTotal += damage.getDamage()

        if damageTotal >= enemyPokemon.getHP():
            continue

        damages.append(
            calculateFullDamage(
                userPokemon=userPokemon,
                enemyPokemon=enemyPokemon,
                critRatio=critRatio,
                move=Move(move=move.getMove(), power=power),
            )
        )

    for i in range(len(powers) - 1):
        if move.getCatagory() != Enums.MoveCatagories.SPECIAL:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.CONTINUOUS_RAGE):
                enemyPokemon.increaseStatStage(stat=Enums.Stats.ATTACK)

    # Since all the moves just do the damage I can just do this:
    enemyPokemon.damageWithList(damages)


def doubleWhammy(
    move: Move, enemyPokemon: Pokemon, userPokemon: Pokemon, critRatio: float = 1 / 24
):

    if enemyPokemon.isFainted():
        return None

    for i in range(2):
        if enemyPokemon.isFainted():
            return None

        damage = calculateFullDamage(
            userPokemon=userPokemon,
            enemyPokemon=enemyPokemon,
            critRatio=critRatio,
            move=move,
        )
        match move.getMove():
            case Enums.Moves.TWINEEDLE:
                enemyPokemon.damage(damage)
                enemyPokemon.percentChanceStatusEffect(
                    percent=20, effect=getDefualtPoison(enemyPokemon)
                )
            case Enums.Moves.BONEMERANG:
                enemyPokemon.damage(damage)
            case Enums.Moves.DOUBLE_KICK:
                enemyPokemon.damage(damage)

    if move.getCatagory() != Enums.MoveCatagories.SPECIAL:
        if enemyPokemon.hasStatusEffect(Enums.StatusEffects.CONTINUOUS_RAGE):
            enemyPokemon.increaseStatStage(stat=Enums.Stats.ATTACK)


def isCrit(critRatio: float):
    if (random.randrange(1, 10000000) / 10000000) <= critRatio:
        return True
    return False


def calculateFullDamage(
    userPokemon: Pokemon, enemyPokemon: Pokemon, move: Move, critRatio: float = 1 / 24
):
    if userPokemon.hasStatusEffect(Enums.StatusEffects.CRIT_MULTI):
        critRateMulti = 4.0
    else:
        critRateMulti = 1.0

    criticalHitRatio = critRatio * critRateMulti

    isCriticalHit = isCrit(criticalHitRatio)

    enemyPokemonsTypes = enemyPokemon.getTypes()
    enemyType1 = enemyPokemonsTypes[0]
    enemyType2 = None

    type2 = 1.0

    if len(enemyPokemonsTypes) == 2:
        enemyType2 = enemyPokemonsTypes[1]
        type2 = calculateTypeMatchup(moveType=move.getType(), defenderType=enemyType2)

    type1 = calculateTypeMatchup(moveType=move.getType(), defenderType=enemyType1)

    if move.getCatagory != Enums.MoveCatagories.SPECIAL:
        match (type1*type2):
            case 0.0:
                currentLogger.textDisplay(move.getMove().value + " had no effect")
            case 1:
                pass
            case 0.5:
                currentLogger.textDisplay(move.getMove().value + " was ineffective")
            case 0.25:
                currentLogger.textDisplay(move.getMove().value + " was very ineffective")
            case 2.0:
                currentLogger.textDisplay(move.getMove().value + " was effective")
            case 4.0:
                currentLogger.textDisplay(move.getMove().value + " was very effective")
    stab = 1.0
    if move.getType() in userPokemon.getTypes():
        stab = 1.5

    power = move.getPower()
    level = userPokemon.getLevel()

    baseDamageParams = None
    damage = None
    attack = None
    defense = None

    if move.getCatagory() == Enums.MoveCatagories.PHYSICAL:
        attack = userPokemon.getBattleStat(Enums.Stats.ATTACK)
        defense = enemyPokemon.getBattleStat(Enums.Stats.DEFENSE)

    if move.getCatagory() == Enums.MoveCatagories.SPECIAL:
        attack = userPokemon.getBattleStat(Enums.Stats.SPATTACK)
        defense = enemyPokemon.getBattleStat(Enums.Stats.SPDEFENSE)

    if attack != None and defense != None and power != None:
        if move.getCatagory() != Enums.MoveCatagories.STATUS:
            baseDamageParams = damageParameters(
                power=power,
                attack=attack,
                defense=defense,
                crit=isCriticalHit,
                level=level,
                type1=type1,
                type2=type2,
                stab=stab,
            )

            damage = Damage(
                damage=calculateDamage(baseDamageParams),
                typeOfDamage=move.getCatagory(),
            )

    return damage


# Calculute the effect a move has
def pokemonMoveEffects(
    move: Move,
    enemyPokemon: Pokemon,
    userPokemon: Pokemon,
):

    # MOVES TO BE IMPLEMENTED (That I don't have the infrasturcture to do right now):
    # -Bide (take damage then hit back with it)
    # -Move Control for DIG (the status effect needs to be managed)
    # -Move Control for FLY (same as dig problem)
    # -Disable (track last moves)
    # -Pokemon Weights for Low kick
    # -Mimic (track last pokemon move)
    # -Miror MOve (kind of same problem as Mimic)
    # -Make mist field effect work
    # -Payday (figure out how to make it work)
    # -Petal Dance Status Effect (ATTACK_RAGE)
    # -Quick attack (priority +1)
    # -Make force swtich for ROAR work
    # -Make TELEPORT force switch work
    # -Sky Attack Charge
    # -Make Bad Posiion damage effects
    # -Make status effects do their things
    # -Make transform work
    # -Whirlwind (force switch)

    # If there are effects like parliysis, the move might not work
    for effect in userPokemon.getBaseStatusEffects():
        match effect:
            case Enums.StatusEffects.PARALYSIS:
                if percentChance(25):
                    currentLogger.textDisplay("Move Failed: Full Paralysis")
                    return MoveReturnInfo(failed=True)
            case Enums.StatusEffects.CHARGING_MOVE:
                currentLogger.textDisplay("Move Failed: Charging other move")
                return MoveReturnInfo(failed=True)
            case Enums.StatusEffects.FLINCH:
                currentLogger.textDisplay("Move Failed: Pokemon Flinched")
                return MoveReturnInfo(failed=True)
            case Enums.StatusEffects.CONTINUOUS_RAGE:
                currentLogger.textDisplay("Contious Rage, Attack Stage Increased")
            case Enums.StatusEffects.BIDE_CHARGE:
                # TODO do the bide charge stuff here
                return MoveReturnInfo()
            case Enums.StatusEffects.RESTING:
                return MoveReturnInfo(failed=True)
            case Enums.StatusEffects.SLEEP:
                return MoveReturnInfo(failed=True)

    userPokemon.recalculateBattleStats()
    enemyPokemon.recalculateBattleStats()

    damage = calculateFullDamage(
        move=move, userPokemon=userPokemon, enemyPokemon=enemyPokemon
    )

    # Accuracy check
    if move.getAccuracy() != None and move.getMove() != Enums.Moves.SWIFT:
        accuracyStat = userPokemon.getBattleStat(Enums.Stats.ACCURACY)
        evasionStat = enemyPokemon.getBattleStat(Enums.Stats.EVASIVENESS)
        moveAccuracy = move.getAccuracy()
        hitChance = moveAccuracy * accuracyStat * evasionStat
        if hitChance > 100:
            hitChance = 100
        if not percentChance(hitChance):
            # Recoil from (High) Jump kick
            if (
                move.getMove() == Enums.Moves.HIGH_JUMP_KICK
                or move.getMove() == Enums.Moves.JUMP_KICK
            ):
                currentLogger.textDisplay(
                    move.getMove().value + " missed and has recoil damage"
                )
                userPokemon.damage(
                    Damage(
                        damage=userPokemon.getStat(Enums.Stats.HP) / 2,
                        typeOfDamage=move.getCatagory(),
                    )
                )
            else:
                currentLogger.textDisplay(move.getMove().value + " missed")

            # To give more info on what happened with the move
            return MoveReturnInfo(missed=True)

    match move.getMove():
        case Enums.Moves.ABSORB:
            enemyPokemon.damage(damage)
            userPokemon.heal(int(math.floor(damage.getDamage() / 2)))

        case Enums.Moves.ACID:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStageDecrease(
                percent=33, stat=Enums.Stats.SPDEFENSE
            )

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
            enemyPokemon.damage(damage)
            launchMultimoveAttack(
                move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon
            )

        case Enums.Moves.BARRIER:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE, num=2)

        case Enums.Moves.BIDE:
            userPokemon.addStatusEffect(
                effect=StatusEffect(
                    effect=Enums.StatusEffects.BIDE_CHARGE,
                    duration=3,
                    endWhenOffField=True,
                    pokemon=userPokemon,
                )
            )

            userPokemon.applyDefualtCharge(duration=3)

        case Enums.Moves.BIND:
            enemyPokemon.damage(damage)
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.TRAP,
                    duration=random.randint(4, 5),
                    pokemon=enemyPokemon,
                )
            )

        case Enums.Moves.BITE:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=30, effect=getDefualtFlinch(enemyPokemon)
            )

        case Enums.Moves.BLIZZARD:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=10, effect=getDefualtFreeze(enemyPokemon)
            )

        case Enums.Moves.BODY_SLAM:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.MINIMIZE):
                enemyPokemon.damage(
                    Damage(
                        damage=damage.getDamage() / 2, typeOfDamage=move.getCatagory()
                    )
                )
            else:
                enemyPokemon.damage(damage)
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                    enemyPokemon.addStatusEffect(getDefualtParalysis(enemyPokemon))

        case Enums.Moves.BONE_CLUB:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=10, effect=getDefualtFlinch(enemyPokemon)
            )

        case Enums.Moves.BONEMERANG:
            doubleWhammy(move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon)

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
                    duration=random.randint(4, 5),
                    pokemon=enemyPokemon,
                )
            )

        case Enums.Moves.COMET_PUNCH:
            enemyPokemon.damage(damage)
            launchMultimoveAttack(
                move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon
            )

        case Enums.Moves.CONFUSE_RAY:
            enemyPokemon.addStatusEffect(getDefualtConfusion(enemyPokemon))

        case Enums.Moves.CONFUSION:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=10, effect=getDefualtConfusion(enemyPokemon)
            )

        case Enums.Moves.CONSTRICT:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStageDecrease(percent=10, stat=Enums.Stats.SPEED)

        case Enums.Moves.CONVERSION:
            userPokemon.changeToTypes(list(enemyPokemon.getTypes()))

        case Enums.Moves.COUNTER:
            if userPokemon.currentTurnPhysicalDamage != 0:
                enemyPokemon.damage(
                    Damage(
                        damage=userPokemon.currentTurnPhysicalDamage * 2,
                        typeOfDamage=move.getCatagory(),
                    )
                )

        case Enums.Moves.CRABHAMMER:
            enemyPokemon.damage(
                calculateFullDamage(
                    move=move,
                    userPokemon=userPokemon,
                    enemyPokemon=enemyPokemon,
                    critRatio=(1 / 8),
                )
            )

        case Enums.Moves.CUT:
            enemyPokemon.damage(damage)

        case Enums.Moves.DEFENSE_CURL:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE)

        case Enums.Moves.DIG:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.DIG, duration=2, pokemon=userPokemon
                )
            )

            userPokemon.applyDefualtCharge(duration=2)

        case Enums.Moves.DISABLE:
            pass  # WIP

        case Enums.Moves.DIZZY_PUNCH:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=20, effect=getDefualtConfusion(enemyPokemon)
            )

        case Enums.Moves.DOUBLE_KICK:
            doubleWhammy(move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon)
        case Enums.Moves.DOUBLE_SLAP:
            enemyPokemon.damage(damage)
            launchMultimoveAttack(
                move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon
            )

        case Enums.Moves.DOUBLE_TEAM:
            userPokemon.increaseStatStage(stat=Enums.Stats.EVASIVENESS)

        case Enums.Moves.DOUBLE_EDGE:
            enemyPokemon.damage(damage)
            userPokemon.damage(
                Damage(damage.getDamage() / 3, Enums.MoveCatagories.STATUS)
            )

        case Enums.Moves.DRAGON_RAGE:
            enemyPokemon.damage(Damage(40, Enums.MoveCatagories.SPECIAL))

        case Enums.Moves.DREAM_EATER:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.SLEEP):
                enemyPokemon.damage(damage)
                userPokemon.heal(int(damage.getDamage() / 2))

        case Enums.Moves.DRILL_PECK:
            enemyPokemon.damage(damage)

        case Enums.Moves.EARTHQUAKE:
            if enemyPokemon.hasStatusEffect(Enums.StatusEffects.DIG):
                enemyPokemon.damage(
                    Damage(
                        damage=damage.getDamage() * 2, typeOfDamage=move.getCatagory()
                    )
                )
            else:
                enemyPokemon.damage(damage)

        case Enums.Moves.EGG_BOMB:
            enemyPokemon.damage(damage)

        case Enums.Moves.EMBER:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=10, effect=getDefualtBurn(enemyPokemon)
            )

        case Enums.Moves.EXPLOSION:
            enemyPokemon.damage(damage)
            userPokemon.faint()

        case Enums.Moves.FIRE_BLAST:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.FIRE):
                enemyPokemon.percentChanceStatusEffect(
                    percent=10, effect=getDefualtBurn(enemyPokemon)
                )

        case Enums.Moves.FIRE_PUNCH:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.FIRE):
                enemyPokemon.percentChanceStatusEffect(
                    percent=10, effect=getDefualtBurn(enemyPokemon)
                )

        case Enums.Moves.FIRE_SPIN:
            enemyPokemon.damage(damage)
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.TRAP,
                    duration=random.randint(4, 5),
                    pokemon=enemyPokemon,
                )
            )

        case Enums.Moves.FISSURE:
            enemyPokemon.faint()

        case Enums.Moves.FLAMETHROWER:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.FIRE):
                enemyPokemon.percentChanceStatusEffect(
                    percent=10, effect=getDefualtBurn(enemyPokemon)
                )

        case Enums.Moves.FLASH:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.ACCURACY)

        case Enums.Moves.FLY:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.FLY,
                    duration=2,
                    endWhenOffField=True,
                    pokemon=userPokemon,
                )
            )

            userPokemon.applyDefualtCharge(duration=2)

        case Enums.Moves.FOCUS_ENERGY:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.CRIT_MULTI,
                    endWhenOffField=True,
                    pokemon=userPokemon,
                )
            )

        case Enums.Moves.FURY_ATTACK:
            enemyPokemon.damage(damage)
            launchMultimoveAttack(
                move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon
            )

        case Enums.Moves.FURY_SWIPES:
            enemyPokemon.damage(damage)
            launchMultimoveAttack(
                move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon
            )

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
                enemyPokemon.damage(Damage(damage.getDamage() * 2, move.getCatagory()))
            elif enemyPokemon.hasStatusEffect(Enums.StatusEffects.SKY_DROP):
                enemyPokemon.damage(Damage(damage.getDamage() * 2, move.getCatagory()))
            else:
                enemyPokemon.damage(damage)

        case Enums.Moves.HARDEN:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE)

        case Enums.Moves.HAZE:
            userPokemon.resetStatStages()
            enemyPokemon.resetStatStages()
            userPokemon.recalculateBattleStats()
            enemyPokemon.recalculateBattleStats()
            currentField.clearEnemyFieldEffect()
            currentField.clearUserFieldEffects()

            enemyPokemon.removeStatusEffect(effect=Enums.StatusEffects.BURN)
            enemyPokemon.removeStatusEffect(effect=Enums.StatusEffects.FREEZE)
            enemyPokemon.removeStatusEffect(effect=Enums.StatusEffects.PARALYSIS)
            enemyPokemon.removeStatusEffect(effect=Enums.StatusEffects.SLEEP)
            enemyPokemon.removeStatusEffect(effect=Enums.StatusEffects.POISON)

            enemyPokemon.removeStatusEffect(effect=Enums.StatusEffects.CONFUSION)
            userPokemon.removeStatusEffect(effect=Enums.StatusEffects.CONFUSION)

            if enemyPokemon.removeStatusEffect(effect=Enums.StatusEffects.BAD_POISON):
                enemyPokemon.applyDefualtPoison()
            if userPokemon.removeStatusEffect(effect=Enums.StatusEffects.BAD_POISON):
                userPokemon.applyDefualtPoison()

            userPokemon.removeStatusEffect(effect=Enums.StatusEffects.CRIT_MULTI)
            enemyPokemon.removeStatusEffect(effect=Enums.StatusEffects.CRIT_MULTI)

            enemyPokemon.removeStatusEffect(Enums.StatusEffects.LEECH_SEED)
            userPokemon.removeStatusEffect(Enums.StatusEffects.LEECH_SEED)

        case Enums.Moves.HEADBUTT:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=30, effect=getDefualtFlinch(enemyPokemon)
            )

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
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.RECHARGE,
                    endWhenOffField=True,
                    duration=2,
                    pokemon=userPokemon,
                )
            )

            userPokemon.applyDefualtCharge(2)

        case Enums.Moves.HYPER_FANG:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=10, effect=getDefualtFlinch(enemyPokemon)
            )

        case Enums.Moves.HYPNOSIS:
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                enemyPokemon.addStatusEffect(
                    StatusEffect(
                        effect=Enums.StatusEffects.SLEEP,
                        duration=random.randint(2, 4),
                        pokemon=enemyPokemon,
                    )
                )

        case Enums.Moves.ICE_BEAM:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                enemyPokemon.percentChanceStatusEffect(
                    percent=10, effect=getDefualtFreeze(enemyPokemon)
                )

        case Enums.Moves.ICE_PUNCH:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                enemyPokemon.percentChanceStatusEffect(
                    percent=10, effect=getDefualtFreeze(enemyPokemon)
                )

        case Enums.Moves.JUMP_KICK:
            enemyPokemon.damage(damage)

        case Enums.Moves.KARATE_CHOP:
            enemyPokemon.damage(
                calculateFullDamage(
                    move=move,
                    userPokemon=userPokemon,
                    enemyPokemon=enemyPokemon,
                    critRatio=(1 / 8),
                )
            )

        case Enums.Moves.KINESIS:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.ACCURACY)

        case Enums.Moves.LEECH_LIFE:
            enemyPokemon.damage(damage)
            userPokemon.heal(int(math.floor(damage.getDamage() / 2)))

        case Enums.Moves.LEECH_SEED:
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.LEECH_SEED,
                    pokemon=enemyPokemon,
                    endWhenOffField=True,
                )
            )

        case Enums.Moves.LEER:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.DEFENSE)

        case Enums.Moves.LICK:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                enemyPokemon.percentChanceStatusEffect(
                    percent=30, effect=getDefualtParalysis(enemyPokemon)
                )

        case Enums.Moves.LIGHT_SCREEN:
            currentField.addUserFieldEffect(
                FieldEffect(
                    effect=Enums.FieldEffects.LIGHT_SCREEN,
                    duration=6,
                    field=currentField,
                    userFieldEffect=True,
                )
            )

        case Enums.Moves.LOVELY_KISS:
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                enemyPokemon.addStatusEffect(
                    StatusEffect(
                        effect=Enums.StatusEffects.SLEEP,
                        pokemon=enemyPokemon,
                        duration=random.randint(2, 3),
                    )
                )

        case Enums.Moves.LOW_KICK:
            enemyPokemon.damage(Damage(damage=50, typeOfDamage=move.getCatagory()))
            # SHOULD BE REALTED TO WEIGHT OF ENEMY POKEMON
            # BUT FOR NOW IT'S JUST CONSTANT 50 DAMAGE TODO

        case Enums.Moves.MEDITATE:
            userPokemon.increaseStatStage(stat=Enums.Stats.ATTACK)

        case Enums.Moves.MEGA_DRAIN:
            enemyPokemon.damage(damage)
            userPokemon.heal(int(math.floor(damage.getDamage() / 2)))

        case Enums.Moves.MEGA_KICK:
            enemyPokemon.damage(damage)

        case Enums.Moves.MEGA_PUNCH:
            enemyPokemon.damage(damage)

        case Enums.Moves.METRONOME:
            pokemonMoveEffects(
                move=Move(random.choice(list(Enums.Moves))),
                enemyPokemon=enemyPokemon,
                userPokemon=userPokemon,
            )

        case Enums.Moves.MIMIC:
            pass  # WIP

        case Enums.Moves.MINIMIZE:
            userPokemon.increaseStatStage(stat=Enums.Stats.EVASIVENESS, num=2)
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.MINIMIZE,
                    pokemon=userPokemon,
                    endWhenOffField=True,
                )
            )

        case Enums.Moves.MIRROR_MOVE:
            pass  # WIP

        case Enums.Moves.MIST:
            currentField.addUserFieldEffect(
                FieldEffect(
                    effect=Enums.FieldEffects.MIST,
                    duration=5,
                    field=currentField,
                    userFieldEffect=True,
                )
            )

        case Enums.Moves.NIGHT_SHADE:
            enemyPokemon.damage(
                Damage(damage=userPokemon.getLevel(), typeOfDamage=move.getCatagory())
            )

        case Enums.Moves.PAY_DAY:
            pass  # WIP

        case Enums.Moves.PECK:
            enemyPokemon.damage(damage)

        case Enums.Moves.PETAL_DANCE:
            enemyPokemon.damage(damage)
            randomNum = random.randint(2, 3)
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.ATTACK_RAGE,
                    duration=randomNum,
                    pokemon=userPokemon,
                )
            )

            userPokemon.applyDefualtCharge(duration=randomNum)

        case Enums.Moves.PIN_MISSILE:
            enemyPokemon.damage(damage)
            launchMultimoveAttack(
                move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon
            )

        case Enums.Moves.POISON_GAS:
            enemyPokemon.applyDefualtPoison()

        case Enums.Moves.POISON_POWDER:
            enemyPokemon.applyDefualtPoison()

        case Enums.Moves.POISON_STING:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=30, effect=getDefualtPoison(enemyPokemon)
            )

        case Enums.Moves.POUND:
            enemyPokemon.damage(damage)

        case Enums.Moves.PSYBEAM:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=10, effect=getDefualtConfusion(enemyPokemon)
            )

        case Enums.Moves.PSYCHIC:
            enemyPokemon.damage(damage)
            if percentChance(30):
                enemyPokemon.decreaseStatStage(stat=Enums.Stats.SPDEFENSE)
                enemyPokemon.decreaseStatStage(stat=Enums.Stats.SPATTACK)

        case Enums.Moves.PSYWAVE:
            damageInt = int(damage.getDamage() * (random.randint(50, 150) / 100))
            damageType = move.getCatagory()
            enemyPokemon.damage(Damage(damage=damageInt, typeOfDamage=damageType))

        case Enums.Moves.QUICK_ATTACK:
            enemyPokemon.damage(damage)

        case Enums.Moves.RAGE:
            enemyPokemon.damage(damage)
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.CONTINUOUS_RAGE, pokemon=userPokemon
                )
            )

        case Enums.Moves.RAZOR_LEAF:
            enemyPokemon.damage(
                calculateFullDamage(
                    move=move,
                    userPokemon=userPokemon,
                    enemyPokemon=enemyPokemon,
                    critRatio=(1 / 8),
                )
            )

        case Enums.Moves.RAZOR_WIND:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.RAZOR_WIND_CHARGE,
                    duration=2,
                    endWhenOffField=True,
                    pokemon=userPokemon,
                )
            )

            userPokemon.applyDefualtCharge(duration=2)

        case Enums.Moves.RECOVER:
            userPokemon.heal(int(userPokemon.getStat(Enums.Stats.HP) / 2))

        case Enums.Moves.REFLECT:
            currentField.addUserFieldEffect(
                FieldEffect(
                    effect=Enums.FieldEffects.REFLECT,
                    duration=5,
                    field=currentField,
                    userFieldEffect=True,
                )
            )

        case Enums.Moves.REST:
            userPokemon.clearStatusEffects()
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.SLEEP, duration=3, pokemon=userPokemon
                )
            )

        case Enums.Moves.ROAR:
            pass  # WIP

        case Enums.Moves.ROCK_SLIDE:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=30, effect=getDefualtFlinch(enemyPokemon)
            )

        case Enums.Moves.ROCK_THROW:
            enemyPokemon.damage(damage)

        case Enums.Moves.ROLLING_KICK:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=30, effect=getDefualtFlinch(enemyPokemon)
            )

        case Enums.Moves.SAND_ATTACK:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.ACCURACY)

        case Enums.Moves.SCRATCH:
            enemyPokemon.damage(damage)

        case Enums.Moves.SCREECH:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.DEFENSE, num=2)

        case Enums.Moves.SEISMIC_TOSS:
            enemyPokemon.damage(
                damage=Damage(userPokemon.getLevel(), typeOfDamage=move.getCatagory())
            )

        case Enums.Moves.SELF_DESTRUCT:
            enemyPokemon.damage(damage)
            userPokemon.faint()

        case Enums.Moves.SHARPEN:
            userPokemon.increaseStatStage(stat=Enums.Stats.ATTACK)

        case Enums.Moves.SING:
            if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                enemyPokemon.addStatusEffect(
                    StatusEffect(
                        effect=Enums.StatusEffects.SLEEP,
                        duration=random.randint(2, 3),
                        pokemon=enemyPokemon,
                    )
                )

        case Enums.Moves.SKULL_BASH:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE)
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.SKULL_BASH_CHARGE,
                    duration=2,
                    endWhenOffField=True,
                    pokemon=userPokemon,
                )
            )

            userPokemon.applyDefualtCharge(duration=2)

        case Enums.Moves.SKY_ATTACK:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.SKY_ATTACK_CHARGE,
                    pokemon=userPokemon,
                    duration=2,
                    endWhenOffField=True,
                )
            )

            userPokemon.applyDefualtCharge(duration=2)

        case Enums.Moves.SLAM:
            enemyPokemon.damage(damage)

        case Enums.Moves.SLASH:
            enemyPokemon.damage(
                calculateFullDamage(
                    move=move,
                    userPokemon=userPokemon,
                    enemyPokemon=enemyPokemon,
                    critRatio=(1 / 8),
                )
            )

        case Enums.Moves.SLEEP_POWDER:
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.SLEEP,
                    duration=random.randint(2, 3),
                    pokemon=enemyPokemon,
                )
            )

        case Enums.Moves.SLUDGE:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=30, effect=getDefualtPoison(enemyPokemon)
            )

        case Enums.Moves.SMOG:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=40, effect=getDefualtPoison(enemyPokemon)
            )

        case Enums.Moves.SMOKESCREEN:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.ACCURACY)

        case Enums.Moves.SOFT_BOILED:
            enemyPokemon.damage(damage)
            userPokemon.heal(int(math.floor(damage.getDamage() / 2)))

        case Enums.Moves.SOLAR_BEAM:
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.SOLAR_BEAM_CHARGE,
                    duration=2,
                    pokemon=userPokemon,
                    endWhenOffField=True,
                )
            )

            userPokemon.applyDefualtCharge(duration=2)

        case Enums.Moves.SONIC_BOOM:
            if not enemyPokemon.hasType(Enums.Types.GHOST):
                enemyPokemon.damage(Damage(damage=20, typeOfDamage=move.getCatagory()))

        case Enums.Moves.SPIKE_CANNON:
            enemyPokemon.damage(damage)
            launchMultimoveAttack(
                move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon
            )

        case Enums.Moves.SPLASH:
            pass  # It doesn't do anything

        case Enums.Moves.SPORE:
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.SLEEP,
                    duration=random.randint(2, 3),
                    pokemon=enemyPokemon,
                )
            )

        case Enums.Moves.STOMP:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=30, effect=getDefualtFlinch(enemyPokemon)
            )

        case Enums.Moves.STRENGTH:
            enemyPokemon.damage(damage)

        case Enums.Moves.STRING_SHOT:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.SPEED, num=2)

        case Enums.Moves.STRUGGLE:
            userPokemon.damage(damage)

        case Enums.Moves.STUN_SPORE:
            if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                if not enemyPokemon.hasStatusEffect(Enums.StatusEffects.SUBSTITUTE):
                    enemyPokemon.applyDefualtParalysis()

        case Enums.Moves.SUBMISSION:
            enemyPokemon.damage(damage)
            userPokemon.damage(
                Damage(
                    damage=int(damage.getDamage() / 4), typeOfDamage=move.getCatagory()
                )
            )

        case Enums.Moves.SUBSTITUTE:
            failed = userPokemon.createSubstitute()

        case Enums.Moves.SUPER_FANG:
            enemyPokemon.damage(
                Damage(damage=enemyPokemon.getHP() / 2, typeOfDamage=move.getCatagory())
            )

        case Enums.Moves.SUPERSONIC:
            enemyPokemon.applyDefualtConfusion()

        case Enums.Moves.SURF:
            enemyPokemon.damage(damage)

        case Enums.Moves.SWIFT:
            enemyPokemon.damage(damage)

        case Enums.Moves.SWORDS_DANCE:
            userPokemon.increaseStatStage(stat=Enums.Stats.ATTACK, num=2)

        case Enums.Moves.TACKLE:
            enemyPokemon.damage(damage)

        case Enums.Moves.TAIL_WHIP:
            enemyPokemon.decreaseStatStage(stat=Enums.Stats.DEFENSE)

        case Enums.Moves.TAKE_DOWN:
            enemyPokemon.damage(damage)
            userPokemon.damage(
                Damage(
                    damage=int(damage.getDamage() / 4), typeOfDamage=move.getCatagory()
                )
            )

        case Enums.Moves.TELEPORT:
            pass  # WIP

        case Enums.Moves.THRASH:
            enemyPokemon.damage(damage)
            userPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.ATTACK_RAGE,
                    duration=random.randint(2, 3),
                    pokemon=userPokemon,
                )
            )

        case Enums.Moves.THUNDER:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                if not enemyPokemon.hasSubstitute():
                    enemyPokemon.percentChanceStatusEffect(
                        percent=30, effect=getDefualtParalysis(enemyPokemon)
                    )

        case Enums.Moves.THUNDER_PUNCH:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                if not enemyPokemon.hasSubstitute():
                    enemyPokemon.percentChanceStatusEffect(
                        percent=10, effect=getDefualtParalysis(enemyPokemon)
                    )

        case Enums.Moves.THUNDER_SHOCK:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                if not enemyPokemon.hasSubstitute():
                    enemyPokemon.percentChanceStatusEffect(
                        percent=10, effect=getDefualtParalysis(enemyPokemon)
                    )

        case Enums.Moves.THUNDER_WAVE:
            if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                if not enemyPokemon.hasSubstitute():
                    enemyPokemon.applyDefualtParalysis()

        case Enums.Moves.THUNDERBOLT:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                if not enemyPokemon.hasSubstitute():
                    enemyPokemon.percentChanceStatusEffect(
                        percent=10, effect=getDefualtParalysis(enemyPokemon)
                    )

        case Enums.Moves.TOXIC:
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.BAD_POISON, pokemon=enemyPokemon
                )
            )

        case Enums.Moves.TRANSFORM:
            pass  # WIP

        case Enums.Moves.TRI_ATTACK:
            enemyPokemon.damage(damage)
            if not enemyPokemon.hasSubstitute():
                if not enemyPokemon.hasType(Enums.Types.FIRE):
                    enemyPokemon.percentChanceStatusEffect(
                        percent=6.67, effect=getDefualtBurn(enemyPokemon)
                    )
                if not enemyPokemon.hasType(Enums.Types.ELECTRIC):
                    enemyPokemon.percentChanceStatusEffect(
                        percent=6.67, effect=getDefualtParalysis(enemyPokemon)
                    )
                if not enemyPokemon.hasType(Enums.Types.ICE):
                    enemyPokemon.percentChanceStatusEffect(
                        percent=6.67, effect=getDefualtFreeze(enemyPokemon)
                    )

        case Enums.Moves.TWINEEDLE:
            doubleWhammy(move=move, enemyPokemon=enemyPokemon, userPokemon=userPokemon)

        case Enums.Moves.VINE_WHIP:
            enemyPokemon.damage(damage)

        case Enums.Moves.VISE_GRIP:
            enemyPokemon.damage(damage)

        case Enums.Moves.WATER_GUN:
            enemyPokemon.damage(damage)

        case Enums.Moves.WATERFALL:
            enemyPokemon.damage(damage)
            enemyPokemon.percentChanceStatusEffect(
                percent=20, effect=getDefualtFlinch(enemyPokemon)
            )

        case Enums.Moves.WHIRLWIND:
            pass  # WIP

        case Enums.Moves.WING_ATTACK:
            enemyPokemon.damage(damage)

        case Enums.Moves.WITHDRAW:
            userPokemon.increaseStatStage(stat=Enums.Stats.DEFENSE)

        case Enums.Moves.WRAP:
            enemyPokemon.addStatusEffect(
                StatusEffect(
                    effect=Enums.StatusEffects.TRAP,
                    duration=random.randint(4, 5),
                    pokemon=enemyPokemon,
                )
            )

    if move.getCatagory() != Enums.MoveCatagories.SPECIAL:
        if enemyPokemon.hasStatusEffect(Enums.StatusEffects.CONTINUOUS_RAGE):
            enemyPokemon.increaseStatStage(stat=Enums.Stats.ATTACK)

    return MoveReturnInfo()


class FieldEffect:
    def __init__(
        self,
        effect: Enums.FieldEffects,
        duration: int,
        field: Field,
        userFieldEffect: bool,
    ):

        self.effect = effect
        self.duration = duration
        self.field = field
        self.userFieldEffect = userFieldEffect

    def isUserFieldEffect(self) -> bool:
        return self.userFieldEffect

    def isEnemyFieldEffect(self) -> bool:
        return not self.userFieldEffect

    def getDuration(self) -> int:
        return self.duration

    def nextTurn(self):
        if self.duration > 0:
            self.duration -= 1
        if self.duration == 0:
            self.endEffect()

    def setDuration(self, duration: int):
        self.duration = duration

    def endEffect(self):
        if self.userFieldEffect:
            self.field.removeUserFieldEffect(self)
        else:
            self.field.removeEnemyFieldEffect(self)


class Field:
    def __init__(self):
        self.userFieldEffects = []
        self.enemyFieldEffects = []

    def addUserFieldEffect(self, fieldEffect: Enums.FieldEffects):
        if fieldEffect not in self.userFieldEffects:
            self.userFieldEffects.append(fieldEffect)
            return True
        return False

    def removeUserFieldEffect(self, fieldEffect: Enums.FieldEffects):
        if fieldEffect in self.userFieldEffects:
            self.userFieldEffects.remove(fieldEffect)
            return True
        return False

    def clearUserFieldEffects(self):
        self.userFieldEffects.clear()

    def addEnemyFieldEffect(self, fieldEffect: Enums.FieldEffects):
        if fieldEffect not in self.enemyFieldEffects:
            self.enemyFieldEffects.append(fieldEffect)
            return True
        return False

    def removeEnemyFieldEffect(self, fieldEffect: Enums.FieldEffects):
        if fieldEffect in self.enemyFieldEffects:
            self.enemyFieldEffects.remove(fieldEffect)
            return True
        return False

    def clearEnemyFieldEffect(self):
        self.enemyFieldEffects.clear()


class Battle:
    def __init__(self, userTeam: PokemonTeam, enemyTeam: PokemonTeam):

        self.userTeam: PokemonTeam = userTeam
        self.enemyTeam: PokemonTeam = enemyTeam

        self.currentUserPokemon: Pokemon = userTeam.getCurrentPokemon()
        self.currentEnemyPokemon: Pokemon = enemyTeam.getCurrentPokemon()

        for userPokemon in self.userTeam.getPokemons():
            userPokemon.battleStart()
        for enemyPokemon in self.enemyTeam.getPokemons():
            enemyPokemon.battleStart()

        self.currentUserPokemon.switchIn()
        self.currentEnemyPokemon.switchIn()

        self.userChoice = None
        self.userMoveChoice = None
        self.userSwitchChoice = None

        self.battleState = Enums.BattleStates.START

    def setCurrentBattleState(self, state: Enums.BattleStates):
        self.battleState = state

    def getCurrentBattleState(self) -> Enums.BattleStates:
        return self.battleState

    def isBattleStateInputs(self):
        if self.battleState == Enums.BattleStates.POLL_ALL_INPUTS:
            return True
        return False

    def isBattleStateForceSwitch(self):
        if self.battleState == Enums.BattleStates.FORCE_USER_SWITCH:
            return True
        return False

    def getUserTeam(self) -> PokemonTeam:
        return self.userTeam

    def getEnemyTeam(self) -> PokemonTeam:
        return self.enemyTeam

    # DECAPRATATED -- DON"T USE
    def pollNewTurnInputs(self):
        userAction = self.getUserChoice()
        enemyAction = self.getEnemyChoice()

        if (
            userAction == Enums.ActionChoice.BATTLE_END
            or enemyAction == Enums.ActionChoice.BATTLE_END
        ):
            return None

        return [userAction, enemyAction]

    def userAbleToSwitch(self):
        return self.currentUserPokemon.ableToSwitch()

    def enemyAbleToSwitch(self):
        return self.currentEnemyPokemon.ableToSwitch()

    def trySwitchUserPokemon(self, pokemonToSwtichTo: Pokemon):
        if self.userAbleToSwitch():
            self.switchUserPokemon(pokemonToSwtichTo)

    def trySwitchEnemyPokemon(self, pokemonToSwtichTo: Pokemon):
        if self.enemyAbleToSwitch():
            self.switchEnemyPokemon(pokemonToSwtichTo)

    def switchUserPokemon(self, pokemonToSwitchTo: Pokemon):
        global switchMon
        if pokemonToSwitchTo == currentBattle.getCurrentUserPokemon():
            return None
        currentLogger.textDisplay(
            "User " + self.getCurrentUserPokemon().getName() + " switched out."
        )

        switchMon = pokemonToSwitchTo

        ui.animateSwitchUserPokemon(switchUser)

        return True

    def switchEnemyPokemon(self, pokemonToSwitchTo: Pokemon):
        global switchMon
        if pokemonToSwitchTo == currentBattle.getCurrentEnemyPokemon():
            return None
        currentLogger.textDisplay(
            "Enemy " + self.getCurrentEnemyPokemon().getName() + " switched out."
        )

        switchMon = pokemonToSwitchTo

        ui.animateSwitchEnemyPokemon(switchEnemy)

        return True

    def nextTurn(self):
        for userPokemon in self.getUserTeam().getPokemons():
            userPokemon.nextTurn()
        self.currentUserPokemon.onFieldNextTurn()

        for enemyPokemon in self.getEnemyTeam().getPokemons():
            enemyPokemon.nextTurn()
        self.currentEnemyPokemon.onFieldNextTurn()

    def getEnemyChoice(self):
        if self.currentEnemyPokemon.isFainted():
            if len(self.enemyTeam.getAlivePokemon()) == 0:
                print("ENEMY TEAM DEAD")
                self.endBattle(didUserWin=True)
                return Enums.ActionChoice.BATTLE_END
            else:
                self.switchEnemyPokemon(random.choice(self.enemyTeam.getAlivePokemon()))
                return Enums.ActionChoice.CHANGE_POKEMON
        else:
            return Enums.ActionChoice.FIGHT

    def getUserChoice(self):
        return self.userChoice

    def getUserMoveChoice(self):
        return self.userMoveChoice

    def getUserSwitchChoice(self):
        return self.userSwitchChoice

    # Functions for having the user input via console instead of GUI
    # DECAPRATATED:
    """
    def getUserPokemonSwitchChoice(self) -> Pokemon:
        while True:
            print("What pokemon do you want to switch to?")
            for index, pokemon in enumerate(self.userTeam.getAlivePokemon()):
                print(str(index + 1) + ". " + pokemon.getName())
            choice = input("Number: ")
            if choice.isnumeric():
                if self.userTeam.getAlivePokemon()[int(choice)-1] != None:
                    return self.userTeam.getAlivePokemon()[int(choice)-1]


    def getUserChoice(self):
        if self.currentUserPokemon.isFainted():
            if len(self.userTeam.getAlivePokemon()) == 0:
                self.endBattle(didUserWin=False)
                return Enums.ActionChoice.BATTLE_END
            else:
                return Enums.ActionChoice.CHANGE_POKEMON
        while True:
            print("Choices are: Exit, Pokemon, or Fight")
            choice = input("What's your choice?: ")
            for choiceValue in list(Enums.ActionChoice):
                if choice.lower().strip(" ") != "battleend":
                    if choice.lower() == choiceValue.value.lower():
                        if choiceValue == Enums.ActionChoice.CHANGE_POKEMON:
                            if self.userAbleToSwitch():
                                return choiceValue
                            else:
                                print("You're locked in battle")   
                        else:
                            return choiceValue


            print("Invalid Choice")

    def setUserChoice(self, choice: Enums.ActionChoice):
        self.userChoice = choice

    def getUserMoveChoice(self) -> Move:
        possibleMoves = self.currentUserPokemon.moveset.getMoves()
        print("What move do you want to choose your options are?")
        for index, move in enumerate(possibleMoves):
            print(str(index+1) + ". " + move.getMove().value + " - " + move.getDescription())


        while True:
            choice = input("Move (enter the number): ")
            for move in possibleMoves:
                if choice.isnumeric() and int(choice) <= len(possibleMoves) and int(choice) > 0:
                    return self.currentUserPokemon.moveset.getMove(int(choice)-1)
            print("Invalid Option")
    """

    def getEnemyMoveChoice(self) -> Move:
        return random.choice(self.currentEnemyPokemon.moveset.getMoves())

    def getCurrentUserPokemon(self):
        return self.currentUserPokemon

    def getCurrentEnemyPokemon(self):
        return self.currentEnemyPokemon

    def endBattle(self, didUserWin: bool):
        if didUserWin == None:
            print("NO ONE WON")
        elif didUserWin == True:
            print("USER WON THE BATTLE")
        else:
            print("ENEMY WON THE BATTLE")


def createRandomPokemon():
    # TODO
    return Pokemon(
        pokemon=random.choice(list(Enums.PokemonList)),
        level=50,
        moveset=MoveSet(
            Move(Enums.Moves.SCRATCH),
            Move(Enums.Moves.FURY_ATTACK),
            Move(Enums.Moves.SAND_ATTACK),
            Move(Enums.Moves.PSYCHIC),
        ),
    )


def createRandomPokemonFromAvailable():
    mon = Enums.PokemonList[str(random.choice(list(Enums.UseablePokemon)).name)]
    return createPokemonFromEnum(mon)


def createRandomMoveset():
    moves = []
    for i in range(4):
        while True:
            move = random.choice(list(Enums.Moves))
            if not move in moves:
                moves.append(move)
                break
    return MoveSet(
        Move(moves[0]),
        Move(moves[1]),
        Move(moves[2]),
        Move(moves[3])
    )

def createPokemonFromEnum(pokemon: Enums.PokemonList):
    return Pokemon(
        pokemon=pokemon,
        level=50,
        moveset=createRandomMoveset(),
    )


def getPremadeTeam():
    team = PokemonTeam()
    team.addPokemon(createPokemonFromEnum(Enums.PokemonList.ABRA))
    team.addPokemon(createPokemonFromEnum(Enums.PokemonList.AERODACTYL))
    team.addPokemon(createPokemonFromEnum(Enums.PokemonList.ALAKAZAM))
    team.addPokemon(createPokemonFromEnum(Enums.PokemonList.ARBOK))
    team.addPokemon(createPokemonFromEnum(Enums.PokemonList.ARCANINE))
    team.addPokemon(createPokemonFromEnum(Enums.PokemonList.ARTICUNO))
    return team


def autoFillPokemonTeam():
    team = PokemonTeam()
    for i in range(6):
        team.addPokemon(createRandomPokemonFromAvailable())

    return team

def sendData():
    ui.setUserAvailableMoves(getUserMoveNames())
    ui.setUserAvailablePokemon(getUserAliveNoneFormatPokemon())

    ui.setCurrentUserPokemon(getCurrentUserPokemon())
    ui.setCurrentEnemyPokemon(getCurrentEnemyPokemon())

def switchUser():
    currentBattle.currentUserPokemon.switchOut()
    currentBattle.currentUserPokemon = switchMon
    currentLogger.textDisplay(
        "User " + currentBattle.getCurrentUserPokemon().getName() + " switched in."
    )
    currentBattle.currentUserPokemon.switchIn()

    sendData()

def switchEnemy():
    currentBattle.currentEnemyPokemon.switchOut()
    currentBattle.currentEnemyPokemon = switchMon
    currentLogger.textDisplay(
        "Enemy " + currentBattle.getCurrentEnemyPokemon().getName() + " switched in."
    )
    currentBattle.currentEnemyPokemon.switchIn()

    sendData()

def fillUserTeam():
    # TODO, to let the user choose the team
    return autoFillPokemonTeam()


def fillEnemyTeam():
    # TODO, make premade enemy teams
    return autoFillPokemonTeam()


def getSwitchUserPokemon() -> Pokemon:
    return currentBattle.userSwitchChoice


def getSwitchEnemyPokemon() -> Pokemon:
    # TODO, pokmeon AI for what pokemon to switch to
    return random.choice(currentBattle.getEnemyTeam().getAlivePokemon())


def managePollResults(pollResults: list[Enums.ActionChoice]):
    userMove = None
    enemyMove = None

    if pollResults == None:
        return False

    if pollResults[0] == Enums.ActionChoice.EXIT:
        print("EXITING THE CODE")
        sys.exit()
        return False

    if pollResults[0] == Enums.ActionChoice.CHANGE_POKEMON and (
        currentBattle.userAbleToSwitch()
        or currentBattle.getCurrentUserPokemon().isFainted()
    ):
        currentBattle.trySwitchUserPokemon(getSwitchUserPokemon())
    else:
        userMove = currentBattle.getUserMoveChoice()
    if pollResults[1] == Enums.ActionChoice.CHANGE_POKEMON and (
        currentBattle.enemyAbleToSwitch()
        or currentBattle.getCurrentEnemyPokemon().isFainted()
    ):
        currentBattle.trySwitchEnemyPokemon(getSwitchEnemyPokemon())
    else:
        enemyMove = currentBattle.getEnemyMoveChoice()
    if pollResults[0] == Enums.ActionChoice.CHANGE_POKEMON and userMove != None:
        print("User trapped on the field")

    return [userMove, enemyMove]


def moveUserWithMove(move: Move):
    if currentBattle.getCurrentUserPokemon().isFainted():
        return None
    currentLogger.setUserTurn()
    currentLogger.textDisplay(
        "User "
        + currentBattle.getCurrentUserPokemon().getName().upper()
        + " moved with "
        + str(move.getMove().value)
    )
    return pokemonMoveEffects(
        move=move,
        userPokemon=currentBattle.getCurrentUserPokemon(),
        enemyPokemon=currentBattle.getCurrentEnemyPokemon(),
    )


def moveEnemyWithMove(move: Move):
    if currentBattle.getCurrentEnemyPokemon().isFainted():
        return None
    currentLogger.setEnemyTurn()
    currentLogger.textDisplay(
        "Enemy "
        + currentBattle.getCurrentEnemyPokemon().getName().upper()
        + " moved with "
        + str(move.getMove().value)
    )
    return pokemonMoveEffects(
        move=move,
        userPokemon=currentBattle.getCurrentEnemyPokemon(),
        enemyPokemon=currentBattle.getCurrentUserPokemon(),
    )


def moveUserFirstWithMove(userMove: Move, enemyMove: Move):
    userMoveReturn = moveUserWithMove(userMove)
    currentBattle.getCurrentUserPokemon().applyStatusEffects()
    enemyMoveReturn = moveEnemyWithMove(enemyMove)
    currentBattle.getCurrentEnemyPokemon().applyStatusEffects()
    return [userMoveReturn, enemyMoveReturn]


def moveEnemyFirstWithMove(userMove: Move, enemyMove: Move):
    enemyMoveReturn = moveEnemyWithMove(enemyMove)
    currentBattle.getCurrentEnemyPokemon().applyStatusEffects()
    userMoveReturn = moveUserWithMove(userMove)
    currentBattle.getCurrentUserPokemon().applyStatusEffects()
    return [userMoveReturn, enemyMoveReturn]


def calculateMoveOrderAndApplyEffects(moves: list[Move]):
    userMove = moves[0]
    enemyMove = moves[1]

    if userMove != None and enemyMove != None:  # The user and the enemy make moves
        if userMove.getPriority() == enemyMove.getPriority():
            if currentBattle.getCurrentUserPokemon().getBattleStat(
                Enums.Stats.SPEED
            ) > currentBattle.getCurrentEnemyPokemon().getBattleStat(Enums.Stats.SPEED):
                return moveUserFirstWithMove(userMove=userMove, enemyMove=enemyMove)
            elif currentBattle.getCurrentUserPokemon().getBattleStat(
                Enums.Stats.SPEED
            ) < currentBattle.getCurrentEnemyPokemon().getBattleStat(Enums.Stats.SPEED):
                return moveEnemyFirstWithMove(userMove=userMove, enemyMove=enemyMove)
            else:
                if percentChance(50):
                    return moveUserFirstWithMove(userMove=userMove, enemyMove=enemyMove)
                else:
                    return moveEnemyFirstWithMove(
                        userMove=userMove, enemyMove=enemyMove
                    )
        elif userMove.getPriority() > enemyMove.getPriority():
            return moveUserFirstWithMove(userMove=userMove, enemyMove=enemyMove)
        elif userMove.getPriority() < enemyMove.getPriority():
            return moveEnemyFirstWithMove(userMove=userMove, enemyMove=enemyMove)
        else:
            return moveUserFirstWithMove(userMove=userMove, enemyMove=enemyMove)

    elif userMove != None:  # Only the user makes a move
        val = [moveUserWithMove(userMove), None]
        currentBattle.getCurrentUserPokemon().applyStatusEffects()
        return val

    elif enemyMove != None:  # Only the enemy makes a move
        val = [None, moveEnemyWithMove(enemyMove)]
        currentBattle.getCurrentEnemyPokemon().applyStatusEffects()
        return val


def convertUItoGameMainOption(mainOption: str):
    if mainOption == None:
        return None
    match mainOption.lower():
        case "fight":
            return Enums.ActionChoice.FIGHT
        case "pokemon":
            return Enums.ActionChoice.CHANGE_POKEMON
        case "item":
            return Enums.ActionChoice.ITEM
        case "run":
            return Enums.ActionChoice.EXIT

    return None


def convertUItoGameSecondOption(secondOption: str):
    if secondOption == None:
        return None


    # If the second option is a pokemon
    pokemons = currentBattle.getUserTeam().getAlivePokemon()
    for mon in pokemons:
        if mon.getName().lower() == secondOption.lower():
            return mon

    # If the second option is a move
    moveNames = currentBattle.getCurrentUserPokemon().getMoveset().getMoveNames()

    if secondOption in moveNames:
        index: int = moveNames.index(secondOption)
        move: Move = currentBattle.getCurrentUserPokemon().getMoveset().getMove(index)
        return move

    # If the second option is an item # TODO

    # Defualt return value
    return None


def getCurrentUserPokemon() -> Pokemon:
    return currentBattle.getCurrentUserPokemon()


def getCurrentEnemyPokemon() -> Pokemon:
    return currentBattle.getCurrentEnemyPokemon()

def startBattle():
    global currentField, currentBattle, currentLogger
    playerTeam = fillUserTeam()
    enemyTeam = fillEnemyTeam()

    currentLogger = MessageLogger()

    currentField = Field()

    currentBattle = Battle(playerTeam, enemyTeam)


def advanceBattleState(choice: Enums.ActionChoice = None, secondaryChoice=None):
    global forceSwitch
    match currentBattle.getCurrentBattleState():
        case Enums.BattleStates.START:
            currentBattle.setCurrentBattleState(Enums.BattleStates.POLL_ALL_INPUTS)

        case Enums.BattleStates.POLL_ALL_INPUTS:
            if choice == None:
                return None

            if secondaryChoice == None:
                return None

            forceSwitch = False
            isUserWinner = False  # FIX WIN CONDITION #TODO

            if choice == Enums.ActionChoice.BATTLE_END:
                if isUserWinner == None:
                    return None
                currentBattle.endBattle(didUserWin=isUserWinner)

            enemyMove = None
            if currentBattle.getEnemyChoice() == Enums.ActionChoice.FIGHT:
                enemyMove = currentBattle.getEnemyMoveChoice()

            match choice:
                case Enums.ActionChoice.EXIT:
                    sys.exit()

                case Enums.ActionChoice.CHANGE_POKEMON:
                    if not (type(secondaryChoice) is Pokemon):
                        return None
                    val = currentBattle.switchUserPokemon(secondaryChoice)
                    if val != None:
                        calculateMoveOrderAndApplyEffects(moves=[None, enemyMove])
                    else:
                        return None

                case Enums.ActionChoice.ITEM:
                    pass  # TODO

                case Enums.ActionChoice.FIGHT:
                    if not (type(secondaryChoice) is Move):
                        return None
                    calculateMoveOrderAndApplyEffects(
                        moves=[secondaryChoice, enemyMove]
                    )

                    if currentBattle.getCurrentUserPokemon().isFainted():
                        forceSwitch = True
                    else:
                        if currentBattle.getCurrentEnemyPokemon().isFainted():
                            currentBattle.switchEnemyPokemon(getSwitchEnemyPokemon())

            currentBattle.setCurrentBattleState(Enums.BattleStates.DISPLAY_MOVE_RESULTS)

        case Enums.BattleStates.FORCE_USER_SWITCH:
            if not (type(secondaryChoice) is Pokemon):
                return None
            currentBattle.switchUserPokemon(secondaryChoice)

            if currentBattle.getCurrentEnemyPokemon().isFainted():
                currentBattle.switchEnemyPokemon(getSwitchEnemyPokemon())

            currentBattle.setCurrentBattleState(Enums.BattleStates.POLL_ALL_INPUTS)

        case Enums.BattleStates.DISPLAY_MOVE_RESULTS:
            if currentLogger.logsLeft() != 0:
                return None
            if forceSwitch:
                currentBattle.setCurrentBattleState(
                    Enums.BattleStates.FORCE_USER_SWITCH
                )
            else:
                currentBattle.setCurrentBattleState(Enums.BattleStates.POLL_ALL_INPUTS)

    return currentBattle.getCurrentBattleState()


def notStartBattleState():
    if currentBattle.getCurrentBattleState() != Enums.BattleStates.START:
        return True
    return False


def getUserAlivePokemonNames():
    userAlivePokemonNames = []
    for mon in currentBattle.getUserTeam().getAlivePokemon():
        userAlivePokemonNames.append(mon.getName())
    return userAlivePokemonNames


def getUserAliveNoneFormatPokemon():
    userAlivePokemonNames = getUserAlivePokemonNames()
    if len(userAlivePokemonNames) < 6:
        for i in range(6 - len(userAlivePokemonNames)):
            userAlivePokemonNames.append(None)
    return userAlivePokemonNames


def getUserMoveNames():
    return currentBattle.getCurrentUserPokemon().getMoveset().getMoveNames()
    # Before this was: return currentBattle.getUserTeam().getCurrentPokemon().getMoveset().getMoveNames()
    # And becuase I just forgot to ever update the userTeam, it just didn't work and it took me so long to find this bug


# DECAPRATATED -- DON'T USE, I JUST DON"T WANT TO GO THROUGH ALL THE EFFORT OF DELETING IT
# REPLACED BY ADVANCE BATTLE STATE
def newTurn():
    currentLogger.nextTurn()

    polledInputs = currentBattle.pollNewTurnInputs()

    if polledInputs == None:
        endBattle()
        return False

    moves = managePollResults(polledInputs)

    if moves == None:
        return False

    currentBattle.getEnemyTeam().nextTurn()
    currentBattle.getUserTeam().nextTurn()

    calculateMoveOrderAndApplyEffects(moves)

    currentBattle.getCurrentUserPokemon().applyStatusEffects()
    currentBattle.getCurrentEnemyPokemon().applyStatusEffects()

    if currentBattle.getCurrentUserPokemon().isFainted():
        currentBattle.switchUserPokemon(getSwitchUserPokemon())
    if currentBattle.getCurrentEnemyPokemon().isFainted():
        currentBattle.switchEnemyPokemon(getSwitchEnemyPokemon())

    currentLogger.printDisplayLogs()

    return True


def endBattle():
    pass


# Setup
def setup():
    loadConstants()


# Main function
def main():
    setup()
    startBattle()


if __name__ == "__main__":
    main()
