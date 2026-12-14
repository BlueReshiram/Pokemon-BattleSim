import turtle, os, time
from gameObjects import ui
from objectCreation import objectCreator
from gameLogic import gameLogic

# Pokemon Showdown Assets used as insperation for this projects assets.

# CONSTANTS:
SCREEN_SIZE = [1200, 900]
SPRITE_MAIN_FILE_PATH = os.getcwd() + "/" + "gameObjects"
KEY_BINDS = {
    "right": ["d", "Right"],
    "left": ["a", "Left"],
    "up": ["w", "Up"],
    "down": ["s", "Down"],
    "a": ["q", "z", "1"],
    "b": ["e", "c", "2"],
    "escape": ["Escape"],
}

# Global Vars:
running = True
started = False


# KEY AND MOUSE FUNCTIONS
def rightButtonBinding():
    ui.moveCurrentButtonMapRight()


def leftButtonBinding():
    ui.moveCurrentButtonMapLeft()


def upButtonBinding():
    ui.moveCurrentButtonMapUp()


def downButtonBinding():
    ui.moveCurrentButtonMapDown()


def aButtonBinding():
    global started
    if started == False:
        started = True
        ui.disableTitleText()
        setupUI()
        return None

    option: ui.OptionSelection = ui.clickCurrentButton()
    if option != None:
        mainOption = option.mainOption
        secondaryOption = option.secondaryOption

        mainOption = gameLogic.convertUItoGameMainOption(mainOption)
        secondaryOption = gameLogic.convertUItoGameSecondOption(secondaryOption)

        if mainOption != None and secondaryOption != None:
            gameLogic.advanceBattleState(
                choice=mainOption, secondaryChoice=secondaryOption
            )

            ui.disableButtonMaps()
            ui.loggerBox.setText(gameLogic.currentLogger.takeALog())

            transferData()
            ui.updateState()

            ui.backToMainSelection(shouldReselectMainOption=False)
            return None

    if (
        gameLogic.currentLogger.logsLeft() == 0
        and not gameLogic.currentBattle.isBattleStateInputs()
    ):
        if (
            gameLogic.notStartBattleState() 
            and not gameLogic.currentBattle.isBattleStateForceSwitch()
        ):
            ui.enableButtonMaps()
            ui.backToMainSelection()

    gameLogic.advanceBattleState()
    
    if gameLogic.currentBattle.isBattleStateInputs():
        ui.enableButtonMaps()
        ui.loggerBox.setText(None)
    else:
        if not gameLogic.currentBattle.isBattleStateForceSwitch():
            ui.loggerBox.setText(gameLogic.currentLogger.takeALog())
        else:
            ui.enableButtonMaps()
            ui.loggerBox.setText("Your pokemon has fainted, switch it")

    if (
        (
            ui.mainSelectOption == "fight"
            or ui.mainSelectOption == "item"
        )
        and gameLogic.currentBattle.isBattleStateForceSwitch()
    ):
        ui.backToMainSelection()

    transferData()

    return None


def bButtonBinding():
    ui.backToMainSelection()


def closeProgramButtonBinding():
    global running
    running = False


# Setting the button bindings for the game
def setButtonBindings(screen: turtle._Screen):
    for key in KEY_BINDS.get("up"):
        screen.onkey(upButtonBinding, key)
    for key in KEY_BINDS.get("down"):
        screen.onkey(downButtonBinding, key)
    for key in KEY_BINDS.get("right"):
        screen.onkey(rightButtonBinding, key)
    for key in KEY_BINDS.get("left"):
        screen.onkey(leftButtonBinding, key)
    for key in KEY_BINDS.get("a"):
        screen.onkey(aButtonBinding, key)
    for key in KEY_BINDS.get("b"):
        screen.onkey(bButtonBinding, key)
    for key in KEY_BINDS.get("escape"):
        screen.onkey(closeProgramButtonBinding, key)


def transferData():
    ui.setUserAvailableMoves(gameLogic.getUserMoveNames())
    ui.setUserAvailablePokemon(gameLogic.getUserAliveNoneFormatPokemon())

    ui.setCurrentUserPokemon(gameLogic.getCurrentUserPokemon())
    ui.setCurrentEnemyPokemon(gameLogic.getCurrentEnemyPokemon())


# Setting everything up
def setup():
    objectCreator.setup(screenSize=SCREEN_SIZE)

    setButtonBindings(objectCreator.screen)

    spriteFiles = {
        "background": os.path.join(SPRITE_MAIN_FILE_PATH, "background.txt"),
    }


    ui.earlySetup()

def setupUI():
    gameLogic.main()

    transferData()

    ui.setup()
    ui.update()

    ui.updateState()


def main():
    setup()

    while running:
        # Key binds (I think)
        turtle.listen()

        if started:
            transferData()

        # Redraw screen
        turtle.update()


main()
