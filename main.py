import turtle, os
from gameObjects import ui
from objectCreation import objectCreator

#CONSTANTS:
spriteMainFilePath = "/Users/main/Desktop/Pokemon-BattleSim/gameObjects"
instructions = {
    "goto" : "a",
    "penup" : "b",
    "pendown" : "c",
    "pensize" : "d",
    "pencolor" : "e"
}
keyBinds = {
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
    pass
def leftButtonBinding():
    pass
def upButtonBinding():
    pass
def downButtonBinding():
    pass
def aButtonBinding():
    pass
def bButtonBinding():
    pass
def closeProgramButtonBinding():
    global running
    running = False

#Setting the button bindings for the game
def setButtonBindings(screen: turtle._Screen):
    for key in keyBinds.get("up"):
        screen.onkey(upButtonBinding, key)
    for key in keyBinds.get("down"):
        screen.onkey(downButtonBinding, key)
    for key in keyBinds.get("right"):
        screen.onkey(rightButtonBinding, key)
    for key in keyBinds.get("left"):
        screen.onkey(leftButtonBinding, key)
    for key in keyBinds.get("a"):
        screen.onkey(aButtonBinding, key)
    for key in keyBinds.get("b"):
        screen.onkey(bButtonBinding, key)
    for key in keyBinds.get("escape"):
        screen.onkey(closeProgramButtonBinding, key)

#Setting everything up
def setup():
    objectCreator.setup()

    setButtonBindings(objectCreator.screen)

    spriteFiles = {
        "background" : os.path.join(spriteMainFilePath, "background.txt"),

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
