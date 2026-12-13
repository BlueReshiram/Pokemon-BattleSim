from enum import Enum

pokemonTypes = ["normal", "fire", "water", "electric", "grass", "ice", "fighting", "poison", 
                "ground", "flying", "psychic", "bug", "ghost", "rock", "dragon"]


class UseablePokemon(Enum):
    ABRA = 63
    AERODACTYL = 142
    ALAKAZAM = 65
    ARBOK = 24
    ARCANINE = 59
    ARTICUNO = 144
    BEEDRILL = 15
    BELLSPROUT = 69
    BLASTOISE = 9
    BULBASAUR = 1
    BUTTERFREE = 12
    CATERPIE = 10
    CHANSEY = 113
    CHARIZARD = 6
    CHARMANDER = 4
    CHARMELEON = 5
    CLEFABLE = 36
    CLEFAIRY = 35
    CLOYSTER = 91
    CUBONE = 104
    DEWGONG = 87
    DIGLETT = 50
    DITTO = 132
    DODRIO = 85
    DODUO = 84
    DRAGONAIR = 148
    DRAGONITE = 149
    DRATINI = 147
    DROWZEE = 96
    DUGTRIO = 51
    EEVEE = 133
    EKANS = 23
    ELECTABUZZ = 125
    ELECTRODE = 101
    EXEGGCUTE = 102
    EXEGGUTOR = 103
    FARFETCHD = 83
    FEAROW = 22
    FLAREON = 136
    GASTLY = 92
    GENGAR = 94
    GEODUDE = 74

class Stats(Enum):
    HP = "HP"
    DEFENSE = "DEFENSE"
    ATTACK = "ATTACK"
    SPEED = "SPEED"
    SPATTACK = "SPATK"
    SPDEFENSE = "SPDEF"
    ACCURACY = "ACCURACY"
    EVASIVENESS = "EVASIVENESS"

class Types(Enum):
    NORMAL = "Normal"
    FIRE = "Fire"
    WATER = "Water"
    ELECTRIC = "Electric"
    GRASS = "Grass"
    ICE = "Ice"
    FIGHTING = "Fighting"
    POISON = "Poison"
    GROUND = "Ground"
    FLYING = "Flying"
    PSYCHIC = "Psychic"
    BUG = "Bug"
    GHOST = "Ghost"
    ROCK = "Rock"
    DRAGON = "Dragon"

class BattleStates(Enum):
    START = 1,
    POLL_ALL_INPUTS = 2
    DISPLAY_MOVE_RESULTS = 3
    FORCE_USER_SWITCH = 4

class StatusEffects(Enum):
    BURN = "BRN"
    FREEZE = "FRZ"
    PARALYSIS = "PAR"
    POISON = "PSN"
    SLEEP = "SLP"
    BAD_POISON = "BPN"
    MINIMIZE = "temp"
    CONFUSION = "temp"
    FLINCH = "temp"
    TRAP = "temp"
    LEECH_SEED = "temp"
    DISABLE = "temp"
    SUBSTITUTE = "temp"
    DIG = "temp"
    FLY = "temp"
    SKY_DROP = "temp"
    CRIT_MULTI = "temp"
    RECHARGE = "temp"
    ATTACK_RAGE = "temp"
    CONTINUOUS_RAGE = "temp"
    RAZOR_WIND_CHARGE = "temp"
    SKULL_BASH_CHARGE = "temp"
    SKY_ATTACK_CHARGE = "temp"
    SOLAR_BEAM_CHARGE = "temp"
    BIDE_CHARGE = "temp"
    CHARGING_MOVE = "temp"
    RESTING = "temp"

class ActionChoice(Enum):
    EXIT = "Exit"
    CHANGE_POKEMON = "Pokemon"
    FIGHT = "Fight"
    BATTLE_END = "Battle End"
    ITEM = "Item"

class FieldEffects(Enum):
    LIGHT_SCREEN = "temp"
    MIST = "temp"
    REFLECT = "temp"

class MoveFailureReasons(Enum):
    FLINCH = "flinch"
    RECHARGE = "recharge"
    SLEEPING = "sleeping"
    MOVE_CHARGE = "move charge"
    ATTACK_RAGE = "attack rage"

class PokemonList(Enum):
    BULBASAUR = 1
    IVYSAUR = 2
    VENUSAUR = 3
    CHARMANDER = 4
    CHARMELEON = 5
    CHARIZARD = 6
    SQUIRTLE = 7
    WARTORTLE = 8
    BLASTOISE = 9
    CATERPIE = 10
    METAPOD = 11
    BUTTERFREE = 12
    WEEDLE = 13
    KAKUNA = 14
    BEEDRILL = 15
    PIDGEY = 16
    PIDGEOTTO = 17
    PIDGEOT = 18
    RATTATA = 19
    RATICATE = 20
    SPEAROW = 21
    FEAROW = 22
    EKANS = 23
    ARBOK = 24
    PIKACHU = 25
    RAICHU = 26
    SANDSHREW = 27
    SANDSLASH = 28
    NIDORAN_F_ = 29
    NIDORINA = 30
    NIDOQUEEN = 31
    NIDORAN_M_ = 32
    NIDORINO = 33
    NIDOKING = 34
    CLEFAIRY = 35
    CLEFABLE = 36
    VULPIX = 37
    NINETALES = 38
    JIGGLYPUFF = 39
    WIGGLYTUFF = 40
    ZUBAT = 41
    GOLBAT = 42
    ODDISH = 43
    GLOOM = 44
    VILEPLUME = 45
    PARAS = 46
    PARASECT = 47
    VENONAT = 48
    VENOMOTH = 49
    DIGLETT = 50
    DUGTRIO = 51
    MEOWTH = 52
    PERSIAN = 53
    PSYDUCK = 54
    GOLDUCK = 55
    MANKEY = 56
    PRIMEAPE = 57
    GROWLITHE = 58
    ARCANINE = 59
    POLIWAG = 60
    POLIWHIRL = 61
    POLIWRATH = 62
    ABRA = 63
    KADABRA = 64
    ALAKAZAM = 65
    MACHOP = 66
    MACHOKE = 67
    MACHAMP = 68
    BELLSPROUT = 69
    WEEPINBELL = 70
    VICTREEBEL = 71
    TENTACOOL = 72
    TENTACRUEL = 73
    GEODUDE = 74
    GRAVELER = 75
    GOLEM = 76
    PONYTA = 77
    RAPIDASH = 78
    SLOWPOKE = 79
    SLOWBRO = 80
    MAGNEMITE = 81
    MAGNETON = 82
    FARFETCHD = 83
    DODUO = 84
    DODRIO = 85
    SEEL = 86
    DEWGONG = 87
    GRIMER = 88
    MUK = 89
    SHELLDER = 90
    CLOYSTER = 91
    GASTLY = 92
    HAUNTER = 93
    GENGAR = 94
    ONIX = 95
    DROWZEE = 96
    HYPNO = 97
    KRABBY = 98
    KINGLER = 99
    VOLTORB = 100
    ELECTRODE = 101
    EXEGGCUTE = 102
    EXEGGUTOR = 103
    CUBONE = 104
    MAROWAK = 105
    HITMONLEE = 106
    HITMONCHAN = 107
    LICKITUNG = 108
    KOFFING = 109
    WEEZING = 110
    RHYHORN = 111
    RHYDON = 112
    CHANSEY = 113
    TANGELA = 114
    KANGASKHAN = 115
    HORSEA = 116
    SEADRA = 117
    GOLDEEN = 118
    SEAKING = 119
    STARYU = 120
    STARMIE = 121
    MR_MIME = 122
    SCYTHER = 123
    JYNX = 124
    ELECTABUZZ = 125
    MAGMAR = 126 
    PINSIR = 127
    TAUROS = 128
    MAGIKARP = 129
    GYARADOS = 130
    LAPRAS = 131
    DITTO = 132
    EEVEE = 133
    VAPOREON = 134
    JOLTEON = 135
    FLAREON = 136
    PORYGON = 137
    OMANYTE = 138
    OMASTAR = 139
    KABUTO = 140
    KABUTOPS = 141
    AERODACTYL = 142
    SNORLAX = 143
    ARTICUNO = 144
    ZAPDOS = 145
    MOLTRES = 146
    DRATINI = 147
    DRAGONAIR = 148
    DRAGONITE = 149
    MEWTWO = 150
    MEW = 151

class MoveCatagories(Enum):
    SPECIAL = "Special"
    PHYSICAL = "Physical"
    STATUS = "Status"

class AvailableMoves(Enum):
    ABSORB = "Absorb"
    ACID = "Acid"
    ACID_ARMOR = "Acid Armor"
    AGILITY = "Agility"
    AMNESIA = "Amnesia"
    AURORA_BEAM = "Aurora Beam"
    BITE = "Bite"
    BLIZZARD = "Blizzard"
    BONE_CLUB = "Bone Club"
    BONEMERANG = "Bonemerang"
    BUBBLE = "Bubble"
    BUBBLE_BEAM = "Bubble Beam"
    CLAMP = "Clamp"
    COMET_PUNCH = "Comet Punch"
    CONFUSE_RAY = "Confuse Ray"
    CONFUSION = "Confusion"
    CRABHAMMER = "Crabhammer"
    CUT = "Cut"
    DEFENSE_CURL = "Defense Curl"
    DIZZY_PUNCH = "Dizzy Punch"
    DOUBLE_KICK = "Double Kick"
    DOUBLE_SLAP = "Double Slap"
    DOUBLE_TEAM = "Double Team"
    DOUBLE_EDGE = "Double-Edge"
    DRAGON_RAGE = "Dragon Rage"
    DREAM_EATER = "Dream Eater"
    DRILL_PECK = "Drill Peck"
    EARTHQUAKE = "Earthquake"
    EGG_BOMB = "Egg Bomb"
    EMBER = "Ember"
    EXPLOSION = "Explosion"
    FIRE_BLAST = "Fire Blast"
    FIRE_PUNCH = "Fire Punch"
    FIRE_SPIN = "Fire Spin"
    FISSURE = "Fissure"
    FLAMETHROWER = "Flamethrower"
    FLASH = "Flash"
    FLY = "Fly"
    FOCUS_ENERGY = "Focus Energy"
    FURY_ATTACK = "Fury Attack"
    FURY_SWIPES = "Fury Swipes"
    GLARE = "Glare"
    GROWL = "Growl"
    GROWTH = "Growth"
    GUILLOTINE = "Guillotine"
    GUST = "Gust"
    HARDEN = "Harden"
    HAZE = "Haze"
    HEADBUTT = "Headbutt"
    HIGH_JUMP_KICK = "High Jump Kick"
    HORN_ATTACK = "Horn Attack"
    HORN_DRILL = "Horn Drill"
    HYDRO_PUMP = "Hydro Pump"
    HYPER_BEAM = "Hyper Beam"
    HYPER_FANG = "Hyper Fang"
    HYPNOSIS = "Hypnosis"
    ICE_BEAM = "Ice Beam"
    ICE_PUNCH = "Ice Punch"
    JUMP_KICK = "Jump Kick"
    KARATE_CHOP = "Karate Chop"
    KINESIS = "Kinesis"
    LEECH_LIFE = "Leech Life"
    LEECH_SEED = "Leech Seed"
    LEER = "Leer"
    LICK = "Lick"
    LIGHT_SCREEN = "Light Screen"
    LOVELY_KISS = "Lovely Kiss"
    LOW_KICK = "Low Kick"
    MEDITATE = "Meditate"
    MEGA_DRAIN = "Mega Drain"
    MEGA_KICK = "Mega Kick"
    MEGA_PUNCH = "Mega Punch"
    MIMIC = "Mimic"
    MINIMIZE = "Minimize"
    MIRROR_MOVE = "Mirror Move"
    MIST = "Mist"
    NIGHT_SHADE = "Night Shade"
    PECK = "Peck"
    PETAL_DANCE = "Petal Dance"
    PIN_MISSILE = "Pin Missile"
    POISON_GAS = "Poison Gas"
    POISON_POWDER = "Poison Powder"
    POISON_STING = "Poison Sting"
    POUND = "Pound"
    PSYBEAM = "Psybeam"
    PSYCHIC = "Psychic"
    PSYWAVE = "Psywave"
    QUICK_ATTACK = "Quick Attack"
    RAGE = "Rage"
    RAZOR_LEAF = "Razor Leaf"
    RAZOR_WIND = "Razor Wind"
    RECOVER = "Recover"
    REFLECT = "Reflect"
    REST = "Rest"
    ROCK_SLIDE = "Rock Slide"
    ROCK_THROW = "Rock Throw"
    ROLLING_KICK = "Rolling Kick"
    SAND_ATTACK = "Sand Attack"
    SCRATCH = "Scratch"
    SCREECH = "Screech"
    SEISMIC_TOSS = "Seismic Toss"
    SELF_DESTRUCT = "Self-Destruct"
    SHARPEN = "Sharpen"
    SING = "Sing"
    SKULL_BASH = "Skull Bash"
    SKY_ATTACK = "Sky Attack"
    SLAM = "Slam"
    SLASH = "Slash"
    SLEEP_POWDER = "Sleep Powder"
    SLUDGE = "Sludge"
    SMOG = "Smog"
    SMOKESCREEN = "Smokescreen"
    SOFT_BOILED = "Soft-Boiled"
    SOLAR_BEAM = "Solar Beam"
    SONIC_BOOM = "Sonic Boom"
    SPIKE_CANNON = "Spike Cannon"
    SPLASH = "Splash"
    SPORE = "Spore"
    STOMP = "Stomp"
    STRENGTH = "Strength"
    STRING_SHOT = "String Shot"
    STRUGGLE = "Struggle"
    STUN_SPORE = "Stun Spore"
    SUBMISSION = "Submission"
    SUBSTITUTE = "Substitute"
    SUPER_FANG = "Super Fang"
    SUPERSONIC = "Supersonic"
    SURF = "Surf"
    SWIFT = "Swift"
    SWORDS_DANCE = "Swords Dance"
    TACKLE = "Tackle"
    TAIL_WHIP = "Tail Whip"
    TAKE_DOWN = "Take Down"
    THUNDER = "Thunder"
    THUNDER_PUNCH = "Thunder Punch"
    THUNDER_SHOCK = "Thunder Shock"
    THUNDER_WAVE = "Thunder Wave"
    THUNDERBOLT = "Thunderbolt"
    TOXIC = "Toxic"
    TRI_ATTACK = "Tri Attack"
    TWINEEDLE = "Twineedle"
    VINE_WHIP = "Vine Whip"
    VISE_GRIP = "Vise Grip"
    WATER_GUN = "Water Gun"
    WATERFALL = "Waterfall"
    WING_ATTACK = "Wing Attack"

class Moves(Enum):
    ABSORB = "Absorb"
    ACID = "Acid"
    ACID_ARMOR = "Acid Armor"
    AGILITY = "Agility"
    AMNESIA = "Amnesia"
    AURORA_BEAM = "Aurora Beam"
    BARRAGE = "Barrage"
    BARRIER = "Barrier"
    BIDE = "Bide"
    BIND = "Bind"
    BITE = "Bite"
    BLIZZARD = "Blizzard"
    BODY_SLAM = "Body Slam"
    BONE_CLUB = "Bone Club"
    BONEMERANG = "Bonemerang"
    BUBBLE = "Bubble"
    BUBBLE_BEAM = "Bubble Beam"
    CLAMP = "Clamp"
    COMET_PUNCH = "Comet Punch"
    CONFUSE_RAY = "Confuse Ray"
    CONFUSION = "Confusion"
    CONSTRICT = "Constrict"
    CONVERSION = "Conversion"
    COUNTER = "Counter"
    CRABHAMMER = "Crabhammer"
    CUT = "Cut"
    DEFENSE_CURL = "Defense Curl"
    DIG = "Dig"
    DISABLE = "Disable"
    DIZZY_PUNCH = "Dizzy Punch"
    DOUBLE_KICK = "Double Kick"
    DOUBLE_SLAP = "Double Slap"
    DOUBLE_TEAM = "Double Team"
    DOUBLE_EDGE = "Double-Edge"
    DRAGON_RAGE = "Dragon Rage"
    DREAM_EATER = "Dream Eater"
    DRILL_PECK = "Drill Peck"
    EARTHQUAKE = "Earthquake"
    EGG_BOMB = "Egg Bomb"
    EMBER = "Ember"
    EXPLOSION = "Explosion"
    FIRE_BLAST = "Fire Blast"
    FIRE_PUNCH = "Fire Punch"
    FIRE_SPIN = "Fire Spin"
    FISSURE = "Fissure"
    FLAMETHROWER = "Flamethrower"
    FLASH = "Flash"
    FLY = "Fly"
    FOCUS_ENERGY = "Focus Energy"
    FURY_ATTACK = "Fury Attack"
    FURY_SWIPES = "Fury Swipes"
    GLARE = "Glare"
    GROWL = "Growl"
    GROWTH = "Growth"
    GUILLOTINE = "Guillotine"
    GUST = "Gust"
    HARDEN = "Harden"
    HAZE = "Haze"
    HEADBUTT = "Headbutt"
    HIGH_JUMP_KICK = "High Jump Kick"
    HORN_ATTACK = "Horn Attack"
    HORN_DRILL = "Horn Drill"
    HYDRO_PUMP = "Hydro Pump"
    HYPER_BEAM = "Hyper Beam"
    HYPER_FANG = "Hyper Fang"
    HYPNOSIS = "Hypnosis"
    ICE_BEAM = "Ice Beam"
    ICE_PUNCH = "Ice Punch"
    JUMP_KICK = "Jump Kick"
    KARATE_CHOP = "Karate Chop"
    KINESIS = "Kinesis"
    LEECH_LIFE = "Leech Life"
    LEECH_SEED = "Leech Seed"
    LEER = "Leer"
    LICK = "Lick"
    LIGHT_SCREEN = "Light Screen"
    LOVELY_KISS = "Lovely Kiss"
    LOW_KICK = "Low Kick"
    MEDITATE = "Meditate"
    MEGA_DRAIN = "Mega Drain"
    MEGA_KICK = "Mega Kick"
    MEGA_PUNCH = "Mega Punch"
    METRONOME = "Metronome"
    MIMIC = "Mimic"
    MINIMIZE = "Minimize"
    MIRROR_MOVE = "Mirror Move"
    MIST = "Mist"
    NIGHT_SHADE = "Night Shade"
    PAY_DAY = "Pay Day"
    PECK = "Peck"
    PETAL_DANCE = "Petal Dance"
    PIN_MISSILE = "Pin Missile"
    POISON_GAS = "Poison Gas"
    POISON_POWDER = "Poison Powder"
    POISON_STING = "Poison Sting"
    POUND = "Pound"
    PSYBEAM = "Psybeam"
    PSYCHIC = "Psychic"
    PSYWAVE = "Psywave"
    QUICK_ATTACK = "Quick Attack"
    RAGE = "Rage"
    RAZOR_LEAF = "Razor Leaf"
    RAZOR_WIND = "Razor Wind"
    RECOVER = "Recover"
    REFLECT = "Reflect"
    REST = "Rest"
    ROAR = "Roar"
    ROCK_SLIDE = "Rock Slide"
    ROCK_THROW = "Rock Throw"
    ROLLING_KICK = "Rolling Kick"
    SAND_ATTACK = "Sand Attack"
    SCRATCH = "Scratch"
    SCREECH = "Screech"
    SEISMIC_TOSS = "Seismic Toss"
    SELF_DESTRUCT = "Self-Destruct"
    SHARPEN = "Sharpen"
    SING = "Sing"
    SKULL_BASH = "Skull Bash"
    SKY_ATTACK = "Sky Attack"
    SLAM = "Slam"
    SLASH = "Slash"
    SLEEP_POWDER = "Sleep Powder"
    SLUDGE = "Sludge"
    SMOG = "Smog"
    SMOKESCREEN = "Smokescreen"
    SOFT_BOILED = "Soft-Boiled"
    SOLAR_BEAM = "Solar Beam"
    SONIC_BOOM = "Sonic Boom"
    SPIKE_CANNON = "Spike Cannon"
    SPLASH = "Splash"
    SPORE = "Spore"
    STOMP = "Stomp"
    STRENGTH = "Strength"
    STRING_SHOT = "String Shot"
    STRUGGLE = "Struggle"
    STUN_SPORE = "Stun Spore"
    SUBMISSION = "Submission"
    SUBSTITUTE = "Substitute"
    SUPER_FANG = "Super Fang"
    SUPERSONIC = "Supersonic"
    SURF = "Surf"
    SWIFT = "Swift"
    SWORDS_DANCE = "Swords Dance"
    TACKLE = "Tackle"
    TAIL_WHIP = "Tail Whip"
    TAKE_DOWN = "Take Down"
    TELEPORT = "Teleport"
    THRASH = "Thrash"
    THUNDER = "Thunder"
    THUNDER_PUNCH = "Thunder Punch"
    THUNDER_SHOCK = "Thunder Shock"
    THUNDER_WAVE = "Thunder Wave"
    THUNDERBOLT = "Thunderbolt"
    TOXIC = "Toxic"
    TRANSFORM = "Transform"
    TRI_ATTACK = "Tri Attack"
    TWINEEDLE = "Twineedle"
    VINE_WHIP = "Vine Whip"
    VISE_GRIP = "Vise Grip"
    WATER_GUN = "Water Gun"
    WATERFALL = "Waterfall"
    WHIRLWIND = "Whirlwind"
    WING_ATTACK = "Wing Attack"
    WITHDRAW = "Withdraw"
    WRAP = "Wrap"

legalMoves = {
    PokemonList.BULBASAUR : [
        Moves.TACKLE,
        Moves.GROWL,
        Moves.LEECH_LIFE,
        Moves.VINE_WHIP,
        Moves.POISON_POWDER,
        Moves.RAZOR_LEAF,
        Moves.GROWTH,
        Moves.SLEEP_POWDER,
        Moves.SOLAR_BEAM,
        Moves.SWORDS_DANCE,
        Moves.TOXIC,
        Moves.BODY_SLAM,
        Moves.TAKE_DOWN,
        Moves.DOUBLE_EDGE,
        Moves.RAGE,
        Moves.MEGA_DRAIN,
        Moves.SOLAR_BEAM,
        Moves.MIMIC,
        Moves.DOUBLE_TEAM,
        Moves.REFLECT,
        Moves.BIDE,
        Moves.REST,
        Moves.SUBSTITUTE,
        Moves.CUT
    ],

    PokemonList.IVYSAUR : [
        Moves.TACKLE,
        Moves.GROWL,
        Moves.LEECH_LIFE,
        Moves.VINE_WHIP,
        Moves.POISON_POWDER,
        Moves.RAZOR_LEAF,
        Moves.GROWTH,
        Moves.SLEEP_POWDER,
        Moves.SOLAR_BEAM,
        Moves.SWORDS_DANCE,
        Moves.TOXIC,
        Moves.BODY_SLAM,
        Moves.TAKE_DOWN,
        Moves.DOUBLE_EDGE,
        Moves.RAGE,
        Moves.MEGA_DRAIN,
        Moves.SOLAR_BEAM,
        Moves.MIMIC,
        Moves.DOUBLE_TEAM,
        Moves.REFLECT,
        Moves.BIDE,
        Moves.REST,
        Moves.SUBSTITUTE,
        Moves.CUT
    ],

    PokemonList.VENUSAUR : [
        Moves.TACKLE,
        Moves.GROWL,
        Moves.LEECH_LIFE,
        Moves.VINE_WHIP,
        Moves.POISON_POWDER,
        Moves.RAZOR_LEAF,
        Moves.GROWTH,
        Moves.SLEEP_POWDER,
        Moves.SOLAR_BEAM,
        Moves.SWORDS_DANCE,
        Moves.TOXIC,
        Moves.BODY_SLAM,
        Moves.TAKE_DOWN,
        Moves.DOUBLE_EDGE,
        Moves.RAGE,
        Moves.MEGA_DRAIN,
        Moves.SOLAR_BEAM,
        Moves.MIMIC,
        Moves.DOUBLE_TEAM,
        Moves.REFLECT,
        Moves.BIDE,
        Moves.REST,
        Moves.SUBSTITUTE,
        Moves.CUT
    ],

    PokemonList.CHARMANDER : [
        Moves.SCRATCH,
        Moves.GROWL,
        Moves.EMBER,
        Moves.LEER,
        Moves.RAGE,
        Moves.SLASH,
        Moves.FLAMETHROWER,
        Moves.FIRE_SPIN,
        Moves.MEGA_PUNCH,
        Moves.SWORDS_DANCE,
        Moves.MEGA_KICK,
        Moves.TOXIC,
        Moves.BODY_SLAM,
        Moves.TAKE_DOWN,
        Moves.DOUBLE_EDGE,
        Moves.SUBMISSION,
        Moves.COUNTER,
        Moves.SEISMIC_TOSS,
        Moves.RAGE,
        Moves.DRAGON_RAGE,
        Moves.DIG,
        Moves.MIMIC,
        Moves.DOUBLE_TEAM,
        Moves.REFLECT,
        Moves.BIDE,
        Moves.FIRE_BLAST,
        Moves.SWIFT,
        Moves.SKULL_BASH,
        Moves.REST,
        Moves.SUBSTITUTE,
        Moves.CUT,
        Moves.STRENGTH
    ],

    PokemonList.CHARMELEON : [
        Moves.SCRATCH,
        Moves.GROWL,
        Moves.EMBER,
        Moves.LEER,
        Moves.RAGE,
        Moves.SLASH,
        Moves.FLAMETHROWER,
        Moves.FIRE_SPIN,
        Moves.MEGA_PUNCH,
        Moves.SWORDS_DANCE,
        Moves.MEGA_KICK,
        Moves.TOXIC,
        Moves.BODY_SLAM,
        Moves.TAKE_DOWN,
        Moves.DOUBLE_EDGE,
        Moves.SUBMISSION,
        Moves.COUNTER,
        Moves.SEISMIC_TOSS,
        Moves.RAGE,
        Moves.DRAGON_RAGE,
        Moves.DIG,
        Moves.MIMIC,
        Moves.DOUBLE_TEAM,
        Moves.REFLECT,
        Moves.BIDE,
        Moves.FIRE_BLAST,
        Moves.SWIFT,
        Moves.SKULL_BASH,
        Moves.REST,
        Moves.SUBSTITUTE,
        Moves.CUT,
        Moves.STRENGTH
    ],

    PokemonList.CHARIZARD : [
        Moves.SCRATCH,
        Moves.GROWL,
        Moves.EMBER,
        Moves.LEER,
        Moves.RAGE,
        Moves.SLASH,
        Moves.FLAMETHROWER,
        Moves.FIRE_SPIN,
        Moves.MEGA_PUNCH,
        Moves.SWORDS_DANCE,
        Moves.MEGA_KICK,
        Moves.TOXIC,
        Moves.BODY_SLAM,
        Moves.TAKE_DOWN,
        Moves.DOUBLE_EDGE,
        Moves.SUBMISSION,
        Moves.COUNTER,
        Moves.SEISMIC_TOSS,
        Moves.RAGE,
        Moves.DRAGON_RAGE,
        Moves.DIG,
        Moves.MIMIC,
        Moves.DOUBLE_TEAM,
        Moves.REFLECT,
        Moves.BIDE,
        Moves.FIRE_BLAST,
        Moves.SWIFT,
        Moves.SKULL_BASH,
        Moves.REST,
        Moves.SUBSTITUTE,
        Moves.CUT,
        Moves.STRENGTH
    ]
}