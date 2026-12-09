from objectCreation import objectCreator

spriteIDS = 0

class Sprite():
    def __init__(self, name: str, drawInstructions: list, pos: list = None, refresh=False, drawSpriteOnLoad=False):
        global spriteIDS
        self.name = name #Name of sprite
        self.drawInstructions = drawInstructions #Drawing instructions of sprite
        self.posX, self.posY = pos[0], pos[1] #Position of sprite

        spriteIDS += 1
        self.spriteID = spriteIDS

        self.refresh = refresh

        self.turtle = objectCreator.getNewTurtle()

        if drawSpriteOnLoad:
            self.drawSprite()

    #Moves the sprite to a location
    def moveTo(self, position: list):
        offsetX = position[0] - self.posX
        offsetY = position[1] - self.posY

        self.drawInstructions = objectCreator.offsetDrawingInstructions(
            instructions=self.drawInstructions,
            offset=[offsetX,offsetY]
        )

    #Sets the canvas a sprite is on
    def setCanvas(self, canvas: Canvas):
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

    def nextFrame(self):
        if self.refresh:
            self.drawSprite()
            
    def drawSprite(self):
        objectCreator.drawWithInstructions(
            instructions=self.drawInstructions, 
            t=self.turtle, 
            clearTurtle=True
        )

    def setDrawInstructions(self, drawInstructions: list):
        self.drawInstructions = drawInstructions

class ProgressBar():
    BAR_WIDTH = 200
    BAR_HEIGHT = 30
    BAR_DENSITY = 0.3

    def __init__(
            self,
            maxVal: float,
            prefix: str="",
            position: list[float]=[0.0,0.0],
            currentVal: float=None,
            size: float=1.0
        ):


        self.maxValue = maxVal
        self.currentValue = maxVal
        if currentVal != None:
            self.currentValue = currentVal

        self.prefix=prefix

        prefixSpriteOffset = [0.0, 0.0]
        self.prefixSprite = Sprite(
            name="progressBarPrefixSprite",
            drawInstructions=objectCreator.generateTextInstructions(
                position=[0.0,0.0],
                text=self.prefix,
                s=size/8,
                a="right"
            ),
            pos=objectCreator.addPositions(position, prefixSpriteOffset),
            refresh=False,
            drawSpriteOnLoad=False
        )
        self.prefixSprite.setCanvas(currentCanvas)
        currentCanvas.addSprite(self.prefixSprite)


        self.barSpritePos = objectCreator.createRectCoords(
            bottemLeftCoords=position, 
            width=self.BAR_WIDTH*size, 
            height=self.BAR_HEIGHT*size)

        self.outLineRectInstructions = objectCreator.generateFillRectInstructions(
                leftBottemCorner=self.barSpritePos[0],
                topRightCorner=self.barSpritePos[1],
                density=0.0,
                hasEdges=True
            )

        self.mainFillRect = self.generateMainFillRectInstructions(percent=self.getPercent())


        self.barSprite = Sprite(
            name="progressBarMainSprite",
            drawInstructions=objectCreator.combineDrawInstructions(self.outLineRectInstructions, self.mainFillRect),
            pos=position,
            refresh=False,
        )


        self.barSprite.setCanvas(currentCanvas)
        currentCanvas.addSprite(self.barSprite)



    def generateMainFillRectInstructions(self, percent: float):
        return objectCreator.generateFillRectInstructions(
                leftBottemCorner=self.barSpritePos[0],
                topRightCorner=[self.barSpritePos[1][0] * percent, self.barSpritePos[1][1]],
                density=0.3,
                hasEdges=True
            )

    def setPercent(self, percent: float):
        if percent >= 0 and percent <= 1:
            self.currentValue = percent * self.maxValue
            return True
        return False

    def setValue(self, val: float):
        if val <= self.maxValue and val >= 0:
            self.currentValue = val
            return True
        return False

    def getPercent(self):
        return (self.currentValue/self.maxValue)

    def update(self):
        self.mainFillRect = self.generateMainFillRectInstructions(percent=self.getPercent())
        self.updateBarDrawInstructions()
        self.barSprite.drawSprite()
        self.prefixSprite.drawSprite()

    def updateBarDrawInstructions(self):
        self.barSprite.setDrawInstructions(objectCreator.combineDrawInstructions(
            self.outLineRectInstructions, 
            self.mainFillRect
        ))



class Canvas():
    def __init__(self):
        self.sprites = {}

    def addSprite(self, sprite: Sprite):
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

    def update(self):
        for sprite in self.getSprites():
            sprite.nextFrame()


def createTextSprite(
        text: str, 
        position: list=None, 
        size: float=None, 
        alignment: str=None, 
        buffer: float=None
    ):
    return Sprite(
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

def setup():
    global currentCanvas, userHealthBar

    currentCanvas = Canvas()

    userHealthBar = ProgressBar(maxVal=100, prefix="HP ")



def update():
    currentCanvas.update()

    userHealthBar.setPercent(0.5)

    userHealthBar.update()