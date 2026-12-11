import turtle, os
from gameObjects import ui
from objectCreation import objectCreator

#CONSTANTS:
SCREEN_SIZE = [1200,900]
SPRITE_MAIN_FILE_PATH = "/Users/main/Desktop/Pokemon-BattleSim/gameObjects"

KEY_BINDS = {
    "right" : ["d", "Right"],
    "left" : ["a", "Left"],
    "up" : ["w", "Up"],
    "down" : ["s", "Down"],
    "a" : ["q", "z", "1"],
    "b" : ["e", "c", "2"],
    "escape" : ["Escape"]
}

#Global Vars:
running = True



#KEY AND MOUSE FUNCTIONS
def rightButtonBinding():
    ui.moveCurrentButtonMapRight()
def leftButtonBinding():
    ui.moveCurrentButtonMapLeft()
def upButtonBinding():
    ui.moveCurrentButtonMapUp()
def downButtonBinding():
    ui.moveCurrentButtonMapDown()
def aButtonBinding():
    currentButtonVal = ui.getCurrentButtonMapValue()
    match currentButtonVal:
        case "fight":
            gotoFightMenue()
        case "pokemon":
            gotoPokemonMenue()
        case "item":
            gotoItemMenue()
        case "run":
            returnToMainMenue()
def bButtonBinding():
    pass
def closeProgramButtonBinding():
    global running
    running = False

#Setting the button bindings for the game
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

def returnToMainMenue():
    pass
def gotoItemMenue():
    pass
def gotoPokemonMenue():
    pass
def gotoFightMenue():
    pass

#Setting everything up
def setup():
    objectCreator.setup(screenSize=SCREEN_SIZE)

    setButtonBindings(objectCreator.screen)

    spriteFiles = {
        "background" : os.path.join(SPRITE_MAIN_FILE_PATH, "background.txt"),

    }


    setupUI()

def setupUI():
    ui.setup()
    ui.update()



def main():
    setup()

    while running:
        turtle.listen()
        turtle.update()

        

main()
