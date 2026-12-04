import turtle, os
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
spriteIDS = 0
running = True

class sprite():
    def __init__(self, name: str, drawInstructions: list, pos: list = None):
        global spriteIDS
        self.name = name #Name of sprite
        self.drawInstructions = drawInstructions #Drawing instructions of sprite
        self.posX, self.posY = pos[0], pos[1] #Position of sprite

        spriteIDS += 1
        self.spriteID = spriteIDS

    #Moves the sprite to a location
    def moveTo(self, position: list):
        offsetX = position[0] - self.posX
        offsetY = position[1] - self.posY

        self.drawInstructions = objectCreator.offsetDrawingInstructions(
            instructions=self.drawInstructions,
            offset=[offsetX,offsetY]
        )

    #Sets the canvas a sprite is on
    def setCanvas(self, canvas: canvas):
        self.canvas = canvas

    #Rests the sprite's canvas
    def removeCanvas(self):
        self.canvas = None


    def deleteSprite(self):
        if self.canvas != None:
            self.canvas.removeSprite((self.getID()))

    #Gets the ID of a sprite
    def getID(self):
        return self.spriteID

    def drawSprite(self):
        objectCreator.drawWithInstructions(self.drawInstructions)


class canvas():
    def __init__(self):
        self.sprites = {}

    def addSprite(self, sprite: sprite):
        self.sprites[sprite.getID] = sprite

    def addSprites(self, sprites: list):
        for sprite in sprites:
            self.addSprite(sprite)

    def removeSprite(self, ID: int):
        self.sprites.get(ID).removeCanvas()
        self.sprites.pop(ID)

    def removeAllSprites(self):
        global spriteIDS
        spriteIDS = 0
        for sprite in self.sprites.values():
            sprite.removeCanvas()
        self.sprites = {}

    def getSprites(self):
        return self.sprites.values()

    def getSprite(self, ID: int):
        return self.sprites.get(ID)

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


def createTextSprite(
        text: str, 
        position: list=None, 
        size: float=None, 
        alignment: str=None, 
        buffer: float=None
    ):
    return sprite(
        instructions=objectCreator.generateTextInstructions(
            text=text,
            position=[0,0],
            s=size,
            a=alignment,
            b=buffer
        ),
        name="textSprite",
        pos=position
    ) 

def main():
    setup()

    objectCreator.drawText(text="some new text", position=[0,0], s=0.5)


    while running:
        turtle.listen()
        turtle.update()


main()
