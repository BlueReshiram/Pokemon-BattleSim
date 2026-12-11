from objectCreation import objectCreator

#CONSTANTS
spriteIDS = 0
#Button Mappings
mainOptionsButtonMap = [
    ["fight", "pokemon"],
    ["item", "run"]
]

class ButtonMap():
    def __init__(
            self,
            map: list[list]
        ):
        self.map = map


        if len(map) != 0:
            self.rows = len(map)
            self.cols = len(map[0])
            self.currentPosition = [0,0]
        else:
            self.rows = 0
            self.cols = 0
            self.currentPosition = None

    def moveLeft(self):
        if self.currentPosition[0] <= 0:
            return False
        self.currentPosition = [self.currentPosition[0] - 1, self.currentPosition[1]]

    def moveRight(self):
        if self.currentPosition[0] >= self.cols - 1:
            return False
        self.currentPosition = [self.currentPosition[0] + 1, self.currentPosition[1]]

    def moveUp(self):
        if self.currentPosition[1] >= 0:
            return False
        self.currentPosition = [self.currentPosition[0], self.currentPosition[1] + 1]

    def moveDown(self):
        if self.currentPosition[1] <= -self.rows + 1:
            return False
        self.currentPosition = [self.currentPosition[0], self.currentPosition[1] - 1]

    def getPosition(self):
        return self.currentPosition

    def setPosition(self, position: list[int]):
        self.currentPosition = position

    def getButtonMap(self):
        return self.map

    def resetCurrentPos(self):
        if self.rows != 0:
            if self.cols != 0:
                self.currentPosition = [0,0]
                return True
        self.currentPosition = None
        return False

    def convertCoordsToMap(self, coords: list[int]):
        col = coords[0]
        row = coords[1]

        try:
            val = self.getButtonMap()[row][col]
        except:
            return None
        else:
            return [row, col]

    def getCurrentButton(self):
        mapPos = self.convertCoordsToMap(self.currentPosition)
        if mapPos != None:
            return self.getButtonMap()[mapPos[0]][mapPos[1]]
        else:
            return None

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
        self.posX = position[0]
        self.posY = position[1]

        self.drawSprite()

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
            instructions=objectCreator.offsetDrawingInstructions(
                instructions=self.drawInstructions,
                offset=[self.posX, self.posY]
            ), 
            t=self.turtle, 
            clearTurtle=True
        )

    def setDrawInstructions(self, drawInstructions: list):
        self.drawInstructions = drawInstructions

class Button():
    def __init__(
            self,
            position: list[float],
            text: str,
            size: float=1,
            startSelected: bool=False
        ):

        self.size = size

        self.textOffset = [50,20]

        self.position = position
        self.text = text
        self.selected = startSelected

        self.pointerDrawInstructions = objectCreator.getInstructionsFromFile(projectDirectory + "gameObjects/gui/pointer/pointer.txt")
        self.pointerDrawInstructions = objectCreator.resizeDrawingFromInstructions(
            origin=[-10,200], 
            dilationScale=size, 
            instructions=self.pointerDrawInstructions
        )
        self.textDrawInstructions = self.generateTextInstructions()

        self.buttonSprite = Sprite(
            name="buttonSprite",
            drawInstructions=self.textDrawInstructions,
            pos=position,
            refresh=False,
            drawSpriteOnLoad=False
        )

        self.update()

    def generateTextInstructions(self):
        if self.isSelected():
            t = 3
        else:
            t = 2
        return objectCreator.generateTextInstructions(
            position=self.textOffset,
            text=self.text,
            s=self.size/2,
            a="left",
            aTop="center",
            thickness=t
        )

    def setText(self, text: str, andUpdate: bool=True):
        self.text = text
        if andUpdate:
            self.update()

    def update(self):
        self.textDrawInstructions = self.generateTextInstructions()
        if self.isSelected():
            fullDrawInstructions = objectCreator.combineDrawInstructions(
                self.generateTextInstructions(),
                self.pointerDrawInstructions
            )
        else:
            fullDrawInstructions = self.textDrawInstructions

        self.buttonSprite.setDrawInstructions(fullDrawInstructions)
        self.buttonSprite.drawSprite()


    def isSelected(self):
        return self.selected
    def isUnselected(self):
        return not self.selected

    def select(self):
        self.selected = True
    def unselect(self):
        self.selected = False

class LoggerBox():
    def __init__(
        self,
        startingText: str=""
    ):
        
        self.currentText = startingText

        outlineSpriteDrawInstructions = objectCreator.getInstructionsFromFile(
            fileDir=projectDirectory + "gameObjects/gui/textBox/textBoxOutline.txt")
        self.outlineSprite = Sprite(
            name="loggerBox",
            drawInstructions=outlineSpriteDrawInstructions,
            pos=[0,0],
            refresh=False,
            drawSpriteOnLoad=False
        )


        self.textOffset = [-570,-180]

        self.textSprite = Sprite(
            name="textSprite",
            pos=self.textOffset,
            refresh=False,
            drawSpriteOnLoad=False,
            drawInstructions=self.generateTextInstructions(self.currentText)
        )

        self.outlineSprite.drawSprite()
        self.textSprite.drawSprite()

    def update(self):
        self.textSprite.setDrawInstructions(self.generateTextInstructions(self.currentText))
        self.textSprite.drawSprite()

    def generateTextInstructions(self, text: str):
        if text=="":
            return []
        textList = spliceTextToNewLines(text=text, maxCharLength=16).split("\n")
        textSize = 0.4
        allLineTextInstructions = []
        yOffset = 0
        lineBuffer = 10
        for textPiece in textList:
            textInstructions = objectCreator.generateTextInstructions(
                position=[0,0],
                text=textPiece,
                s=textSize,
                a="left",
                thickness=2
            )
            textInstructions = objectCreator.offsetDrawingInstructions(instructions=textInstructions, offset=[0,yOffset])
            allLineTextInstructions = objectCreator.combineDrawInstructions(allLineTextInstructions, textInstructions)
            yOffset -= objectCreator.getDrawingHeightFromInstructions(textInstructions) - lineBuffer

        return allLineTextInstructions

    def setText(self, text: str="", updateAfter: bool=True):
        self.currentText = text
        if updateAfter:
            self.update()
    def clearText(self, updateAfter: bool=True):
        self.currentText = ""
        if updateAfter:
            self.update()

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

# For testing purposes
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

def moveCurrentButtonMapLeft():
    currentButtonMap.moveLeft()
    reloadButtonSelection()

def moveCurrentButtonMapRight():
    currentButtonMap.moveRight()
    reloadButtonSelection()

def moveCurrentButtonMapUp():
    currentButtonMap.moveUp()
    reloadButtonSelection()

def moveCurrentButtonMapDown():
    currentButtonMap.moveDown()
    reloadButtonSelection()

def getCurrentButtonMapValue():
    currentButtonMap.getCurrentButton()

def unselectAllButtons():
    fightButton.unselect()
    pokemonButton.unselect()
    itemButton.unselect()
    runButton.unselect()

def updateAllButtons():
    fightButton.update()
    pokemonButton.update()
    itemButton.update()
    runButton.update()

def reloadButtonSelection():
    currentButton = currentButtonMap.getCurrentButton()
    unselectAllButtons()
    match currentButton:
        case "fight":
            fightButton.select()
        case "pokemon":
            pokemonButton.select()
        case "item":
            itemButton.select()
        case "run":
            runButton.select()
    updateAllButtons()

def spliceTextToNewLines(text: str, maxCharLength: int):
    fullText = text.split(" ")
    textArr = []
    countingLength = 0
    for index, textPiece in enumerate(fullText):
        countingLength += len(textPiece)
        if countingLength >= maxCharLength:
            textArr.append("\n")
            countingLength = len(textPiece)
        else:
            if index != 0:
                textArr.append(" ")
        textArr.append(textPiece)

    return "".join(textArr)


def setup():
    global currentCanvas, userHealthBar, projectDirectory, button1, loggerBox, currentButtonMap
    global fightButton, pokemonButton, itemButton, runButton

    projectDirectory = objectCreator.projectDir

    currentCanvas = Canvas()

    currentButtonMap = ButtonMap(map=mainOptionsButtonMap)

    userHealthBar = ProgressBar(maxVal=100, prefix="HP ")

    loggerBox = LoggerBox("PIKACHU Used thunderbolt some more text")

    fightButton = Button(position=[15,-230], text="Fight", size=0.9)

    pokemonButton = Button(position=[275,-230], text="Pokemon", size=0.9)

    itemButton = Button(position=[15,-375], text="Item", size=0.9)

    runButton = Button(position=[275,-375], text="Run", size=0.9)




def update():
    currentCanvas.update()

    userHealthBar.setPercent(0.5)

    userHealthBar.update()

    loggerBox.update()

