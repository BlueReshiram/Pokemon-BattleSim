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
        self.sprites.pop(ID)

    def removeAllSprites(self):
        global spriteIDS
        spriteIDS = 0
        self.sprites = {}

    def getSprites(self):
        return self.sprites.values()

    def getSprite(self, ID: int):
        return self.sprites.get(ID)



def setup():
    objectCreator.setup()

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
    return sprite("textSprite") 

def main():
    setup()

    objectCreator.drawText(text="some new text", position=[0,0], s=0.5)


    while True:
        turtle.listen()
        turtle.update()


main()
