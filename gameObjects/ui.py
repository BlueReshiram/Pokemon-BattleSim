from __future__ import annotations
from objectCreation import objectCreator
import sys, time


class CurrentPokemonSprite:
    def __init__(self, userPokemon: bool, pos: list):
        self.isUserPokemon = userPokemon
        self.position = pos

        self.updateDrawInstructions(doUpdateDrawInstructions=False)

        self.sprite = Sprite(
            name="PokemonSprite",
            drawInstructions=self.drawInstructions,
            pos=[0,0],
        )

        update()

    def updateDrawInstructions(self, doUpdateDrawInstructions: bool = True):
        if self.isUserPokemon:
            self.drawInstructions = getCurrentUserPokemonDrawInstructions()
        else:
            self.drawInstructions = getCurrentEnemyPokemonDrawInstructions()

        self.drawInstructions = objectCreator.offsetDrawingInstructions(
            instructions=self.drawInstructions, 
            offset=self.position
        )

        if doUpdateDrawInstructions:
            self.drawInstructions.insert(0, ["pensize", 3])
            self.sprite.setDrawInstructions(self.drawInstructions)


    

    def update(self):
        self.updateDrawInstructions()
        self.sprite.drawSprite()


class TeamBorder:
    def __init__(self, pos: list, flipped: bool):
        self.position = pos
        self.flipped = flipped

        spriteInstrucitons = objectCreator.getInstructionsFromFile(
            projectDirectory + "gameObjects/gui/border/teamBorder.txt"
        )
        if self.flipped:
            spriteInstrucitons = objectCreator.horizontalFlipInstructionsAroundOrigin(
                spriteInstrucitons
            )

        self.borderSprite = Sprite(
            name="borderTeamInfoSprite",
            drawInstructions=spriteInstrucitons,
            pos=self.position,
        )

    def update(self):
        self.borderSprite.drawSprite()


class ButtonMap:
    def __init__(self, map: list[list]):
        self.map = map

        if len(map) != 0:
            self.rows = len(map)
            self.cols = len(map[0])
            self.currentPosition = [0, 0]
        else:
            self.rows = 0
            self.cols = 0
            self.currentPosition = None

    def getRows(self):
        return self.rows

    def getCols(self):
        return self.cols

    def movePos(self, pos: list[int]):
        if buttonMapsDisabled:
            return False
        if self.getButtonMap()[abs(pos[1])][abs(pos[0])] == None:
            return False
        self.currentPosition = pos
        return True

    def moveLeft(self):
        if self.currentPosition[0] <= 0:
            return False
        pos = [self.currentPosition[0] - 1, self.currentPosition[1]]
        return self.movePos(pos)

    def moveRight(self):
        if self.currentPosition[0] >= self.cols - 1:
            return False
        pos = [self.currentPosition[0] + 1, self.currentPosition[1]]
        return self.movePos(pos)

    def moveUp(self):
        if self.currentPosition[1] >= 0:
            return False
        pos = [self.currentPosition[0], self.currentPosition[1] + 1]
        return self.movePos(pos)

    def moveDown(self):
        if self.currentPosition[1] <= -self.rows + 1:
            return False
        pos = [self.currentPosition[0], self.currentPosition[1] - 1]
        return self.movePos(pos)

    def getPosition(self):
        return self.currentPosition

    def setPosition(self, position: list[int]):
        self.currentPosition = position

    def getButtonMap(self):
        return self.map

    def resetCurrentPos(self):
        if self.rows != 0:
            if self.cols != 0:
                self.currentPosition = [0, 0]
                return True
        self.currentPosition = None
        return False

    def getValues(self):
        vals = []
        for row in self.map:
            for somthing in row:
                vals.append(somthing)

        return vals

    def convertCoordsToMap(self, coords: list[int]):
        col = abs(coords[0])
        row = abs(coords[1])

        try:
            val = self.getButtonMap()[row][col]
        except:
            return None
        else:
            return [row, col]

    def getCurrentButton(self):
        if buttonMapsDisabled:
            return None
        mapPos = self.convertCoordsToMap(self.currentPosition)
        if mapPos != None:
            return self.getButtonMap()[mapPos[0]][mapPos[1]]
        else:
            return None


class Sprite:
    def __init__(
        self,
        name: str,
        drawInstructions: list,
        pos: list = [0, 0],
        refresh=False,
        drawSpriteOnLoad=False,
        canvas=None,
    ):
        global spriteIDS
        self.name = name  # Name of sprite
        self.drawInstructions = drawInstructions  # Drawing instructions of sprite
        self.posX, self.posY = pos[0], pos[1]  # Position of sprite

        spriteIDS += 1
        self.spriteID = spriteIDS

        self.canvas = canvas

        self.refresh = refresh

        self.turtle = objectCreator.getNewTurtle()

        if drawSpriteOnLoad:
            self.drawSprite()

    # Moves the sprite to a location
    def moveTo(self, position: list):
        self.posX = position[0]
        self.posY = position[1]

        self.drawSprite()

    # Sets the canvas a sprite is on
    def setCanvas(self, canvas: Canvas):
        self.canvas = canvas

    # Rests the sprite's canvas
    def removeCanvas(self):
        self.canvas = None

    def deleteSprite(self):
        self.setDrawInstructions([])
        self.drawSprite()
        if self.canvas != None:
            self.canvas.removeSprite((self.getID()))

    # Gets the ID of a sprite
    def getID(self):
        return self.spriteID

    def nextFrame(self):
        if self.refresh:
            self.drawSprite()

    def drawSprite(self):
        objectCreator.drawWithInstructions(
            instructions=objectCreator.offsetDrawingInstructions(
                instructions=self.drawInstructions, offset=[self.posX, self.posY]
            ),
            t=self.turtle,
            clearTurtle=True,
        )

    def setDrawInstructions(self, drawInstructions: list):
        self.drawInstructions = drawInstructions


class Button:
    def __init__(
        self,
        position: list[float],
        text: str,
        size: float = 1,
        startSelected: bool = False,
        startHidden: bool = False,
    ):

        self.hidden = startHidden

        self.size = size

        self.textOffset = [40, 20]
    

        self.position = position

        if text == None:
            self.text = ""
        else:
            self.text = text

        self.selected = startSelected

        self.pointerDrawInstructions = objectCreator.getInstructionsFromFile(
            projectDirectory + "gameObjects/gui/pointer/pointer.txt"
        )

        POINTER_OFFSET = [40, 20]

        self.pointerDrawInstructions = objectCreator.offsetDrawingInstructions(
            instructions=self.pointerDrawInstructions,
            offset=POINTER_OFFSET
        )

        self.pointerDrawInstructions = objectCreator.resizeDrawingFromInstructions(
            origin=[0, 0],
            dilationScale=size,
            instructions=self.pointerDrawInstructions,
        )
        self.textDrawInstructions = self.generateTextInstructions()

        self.buttonSprite = Sprite(
            name="buttonSprite",
            drawInstructions=self.textDrawInstructions,
            pos=position,
            refresh=False,
            drawSpriteOnLoad=False,
        )

        self.update()

    def hide(self):
        self.hidden = True
        self.update()

    def show(self):
        self.hidden = False
        self.update()

    def isHidden(self) -> bool:
        return self.hidden

    def generateTextInstructions(self):
        if self.isSelected():
            t = 3
        else:
            t = 2
        return objectCreator.generateTextInstructions(
            position=self.textOffset,
            text=self.text,
            s=self.size / 2,
            a="left",
            aTop="center",
            thickness=t,
        )

    def setText(self, text: str, andUpdate: bool = True):
        self.text = text
        if text == None:
            self.text = ""
        if andUpdate:
            self.update()

    def update(self):
        self.textDrawInstructions = self.generateTextInstructions()
        if self.isSelected():
            fullDrawInstructions = objectCreator.combineDrawInstructions(
                self.generateTextInstructions(), self.pointerDrawInstructions
            )
        else:
            fullDrawInstructions = self.textDrawInstructions

        if self.isHidden():
            fullDrawInstructions = []

        self.buttonSprite.setDrawInstructions(fullDrawInstructions)
        self.buttonSprite.drawSprite()

        return True

    def isSelected(self):
        return self.selected

    def isUnselected(self):
        return not self.selected

    def select(self):
        self.selected = True

    def unselect(self):
        self.selected = False


class LoggerBox:
    def __init__(self, startingText: str = "", autoSpliceText: bool = True):

        self.currentText = startingText

        self.autoSpliceText = autoSpliceText

        outlineSpriteDrawInstructions = objectCreator.getInstructionsFromFile(
            fileDir=projectDirectory + "gameObjects/gui/textBox/textBoxOutline.txt"
        )
        self.outlineSprite = Sprite(
            name="loggerBox",
            drawInstructions=outlineSpriteDrawInstructions,
            pos=[0, 0],
            refresh=False,
            drawSpriteOnLoad=False,
        )

        self.textOffset = [-570, -180]

        self.textSprite = Sprite(
            name="textSprite",
            pos=self.textOffset,
            refresh=False,
            drawSpriteOnLoad=False,
            drawInstructions=self.generateTextInstructions(self.currentText),
        )

        self.outlineSprite.drawSprite()
        self.textSprite.drawSprite()

    def enableAutoSplice(self):
        self.autoSpliceText = True

    def disableAutoSplice(self):
        self.autoSpliceText = False

    def update(self):
        self.textSprite.setDrawInstructions(
            self.generateTextInstructions(self.currentText)
        )
        self.textSprite.drawSprite()

    def generateTextInstructions(self, text: str):
        if text == "":
            return []
        if self.autoSpliceText:
            textList = spliceTextToNewLines(text=text, maxCharLength=16).split("\n")
        else:
            textList = text.split("\n")
        textSize = 0.3
        allLineTextInstructions = []
        yOffset = 0
        lineBuffer = 10
        for textPiece in textList:
            textInstructions = objectCreator.generateTextInstructions(
                position=[0, 0], text=textPiece, s=textSize, a="left", thickness=2
            )
            textInstructions = objectCreator.offsetDrawingInstructions(
                instructions=textInstructions, offset=[0, yOffset]
            )
            allLineTextInstructions = objectCreator.combineDrawInstructions(
                allLineTextInstructions, textInstructions
            )
            yOffset -= (
                objectCreator.getDrawingHeightFromInstructions(textInstructions)
                - lineBuffer
            )

        return allLineTextInstructions

    def setText(self, text: str = "", updateAfter: bool = True):
        if text != None:
            self.currentText = text
        else:
            self.currentText = ""
        if updateAfter:
            self.update()

    def clearText(self, updateAfter: bool = True):
        self.currentText = ""
        if updateAfter:
            self.update()


class ProgressBar:
    BAR_WIDTH = 350
    BAR_HEIGHT = 20
    BAR_DENSITY = 0.5
    EDGE_THICKNESS = 2

    def __init__(
        self,
        maxVal: float,
        isUserTeam: bool,
        prefix: str = "",
        position: list[float] = [0.0, 0.0],
        currentVal: float = None,
        size: float = 1.0,
    ):

        self.isUserTeam = isUserTeam

        self.maxValue = maxVal
        self.currentValue = maxVal
        if currentVal != None:
            self.currentValue = currentVal

        self.prefix = prefix

        prefixSpriteOffset = [0.0, 0.0]
        self.prefixSprite = Sprite(
            name="progressBarPrefixSprite",
            drawInstructions=objectCreator.generateTextInstructions(
                position=position,
                text=self.prefix,
                s=size / 8,
                a="right",
                aTop="center",
                thickness=3,
            ),
            pos=objectCreator.addPositions(position, prefixSpriteOffset),
            refresh=False,
            drawSpriteOnLoad=False,
        )
        self.prefixSprite.setCanvas(currentCanvas)
        currentCanvas.addSprite(self.prefixSprite)

        self.barSpritePos = objectCreator.createRectCoords(
            bottemLeftCoords=position,
            width=self.BAR_WIDTH * size,
            height=self.BAR_HEIGHT * size,
        )

        self.outLineRectInstructions = objectCreator.generateFillRectInstructions(
            leftBottemCorner=self.barSpritePos[0],
            topRightCorner=self.barSpritePos[1],
            density=0.0,
            hasEdges=True,
            edgeThickness=self.EDGE_THICKNESS,
        )

        self.mainFillRect = self.generateMainFillRectInstructions(
            percent=self.getPercent()
        )

        self.barSprite = Sprite(
            name="progressBarMainSprite",
            drawInstructions=objectCreator.combineDrawInstructions(
                self.outLineRectInstructions, self.mainFillRect
            ),
            pos=position,
            refresh=False,
        )

        self.barSprite.setCanvas(currentCanvas)
        currentCanvas.addSprite(self.barSprite)

    def generateMainFillRectInstructions(self, percent: float):
        if percent > 0 and percent <= 1:
            return objectCreator.generateFillRectInstructions(
                leftBottemCorner=self.barSpritePos[0],
                topRightCorner=[
                    (self.barSpritePos[1][0] - self.barSpritePos[0][0]) * percent
                    + self.barSpritePos[0][0],
                    self.barSpritePos[1][1],
                ],
                density=self.BAR_DENSITY,
                hasEdges=True,
            )
        else:
            return objectCreator.generateFillRectInstructions(
                leftBottemCorner=self.barSpritePos[0],
                topRightCorner=self.barSpritePos[1],
                density=0,
                hasEdges=True,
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
        if self.isUserTeam == None:
            return self.currentValue / self.maxValue
        else:
            if self.isUserTeam == True:
                percent = currentUserPokemon.getHPPercent()
                if percent < 0:
                    return 0.0
                else:
                    return percent
            elif self.isUserTeam == False:
                percent = currentEnemyPokemon.getHPPercent()
                if percent < 0:
                    return 0.0
                else:
                    return percent
            else:
                return 0.0

    def update(self):
        self.mainFillRect = self.generateMainFillRectInstructions(
            percent=self.getPercent()
        )
        self.updateBarDrawInstructions()
        self.barSprite.drawSprite()
        self.prefixSprite.drawSprite()

    def updateBarDrawInstructions(self):
        self.barSprite.setDrawInstructions(
            objectCreator.combineDrawInstructions(
                self.outLineRectInstructions, self.mainFillRect
            )
        )


class TeamMonNameText:
    def __init__(self, pos: list, userTeam: bool):

        TEXT_OFFSET = [0, 0]
        self.TEXT_THICKNESS = 3
        self.TEXT_SIZE = 0.5

        self.userTeam = userTeam
        self.pos = pos

        self.textSprite = Sprite(
            name="teamMonNameTextSprite",
            drawInstructions=[],
            pos=objectCreator.addPositions(TEXT_OFFSET, self.pos),
            refresh=False,
        )

        update()

    def update(self):
        if self.userTeam:
            self.text = currentUserPokemon.getName()
        else:
            self.text = currentEnemyPokemon.getName()

        self.textSprite.setDrawInstructions(
            objectCreator.generateTextInstructions(
                position=[0, 0],
                text=self.text,
                s=self.TEXT_SIZE,
                a="left",
                aTop="bottom",
                thickness=self.TEXT_THICKNESS,
            )
        )

        self.textSprite.drawSprite()


# WIP, might just not do since it's not really nessacary
class TeamInfoBox:
    def __init__(
        self, hpBar: ProgressBar, monNameText: TeamMonNameText, pos: list, flipped: bool
    ):
        self.flipped = flipped
        self.pos = pos
        self.hpBar = hpBar
        self.textObject = monNameText

    def update():
        pass


class Canvas:
    def __init__(self):
        self.sprites = {}

    def addSprite(self, sprite: Sprite):
        self.sprites[sprite.getID()] = sprite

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


class OptionSelection:
    def __init__(self, mainOption: str, secondaryOption: str):
        self.mainOption = mainOption
        self.secondaryOption = secondaryOption

    def isSwitchOption(self) -> bool:
        if self.mainOption.lower() == "pokemon":
            return True
        return False

    def isFightOption(self) -> bool:
        if self.mainOption.lower() == "fight":
            return True
        return False

    def isExitOption(self) -> bool:
        if self.mainOption.lower() == "run":
            return True
        return False

    def isItemOption(self) -> bool:
        if self.mainOption.lower() == "item":
            return True
        return False

    def getMoveChoice(self):
        if self.isFightOption():
            return self.secondaryOption
        return None

    def getPokemonChoice(self):
        if self.isSwitchOption():
            return self.secondaryOption
        return None


class boxOfOutlines:
    def __init__(
        self,
        position,
    ):
        outlineSpriteDrawInstructions = objectCreator.getInstructionsFromFile(
            fileDir=projectDirectory + "gameObjects/gui/textBox/textBoxOutline.txt"
        )
        self.outlineSprite = Sprite(
            name="loggerBox",
            drawInstructions=outlineSpriteDrawInstructions,
            pos=position,
            refresh=False,
            drawSpriteOnLoad=False,
        )

        self.outlineSprite.drawSprite()

    def delete(self):
        self.outlineSprite.setDrawInstructions([])
        self.outlineSprite.drawSprite()


def applyFunctionToObjectInList(l: list, func: function):
    for item in l:
        func(item)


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
    return currentButtonMap.getCurrentButton()

def hasSecondarySelection():
    if subSelectOption == None:
        return False
    return True

def unselectAllButtons():
    applyFunctionToObjectInList(l=uiButtons, func=lambda x: x.unselect())
    applyFunctionToObjectInList(l=getPokemonButtons(), func=lambda x: x.unselect())
    applyFunctionToObjectInList(l=getMoveButtons(), func=lambda x: x.unselect())


def updateAllButtons():
    applyFunctionToObjectInList(l=uiButtons, func=lambda x: x.update())
    applyFunctionToObjectInList(l=getPokemonButtons(), func=lambda x: x.update())
    applyFunctionToObjectInList(l=getMoveButtons(), func=lambda x: x.update())


def reloadButtonSelection():
    global mainSelectOption, subSelectOption
    currentButton = currentButtonMap.getCurrentButton()

    unselectAllButtons()

    if currentButton == None:
        updateAllButtons()
        return None
    match currentButton.lower():
        case "fight":
            fightButton.select()
            mainSelectOption = currentButton
        case "pokemon":
            pokemonButton.select()
            mainSelectOption = currentButton
        case "item":
            itemButton.select()
            mainSelectOption = currentButton
        case "run":
            runButton.select()
            mainSelectOption = currentButton
        case _:
            match mainSelectOption.lower():
                case "fight":
                    index = currentButtonMap.getValues().index(currentButton)
                    unselectAllButtons()
                    getMoveButtons()[index].select()
                    updateAllButtons()
                case "pokemon":
                    index = currentButtonMap.getValues().index(currentButton)
                    unselectAllButtons()
                    getPokemonButtons()[index].select()
                    updateAllButtons()
            subSelectOption = currentButton
    updateAllButtons()


def getMainButtons() -> list[Button]:
    return [fightButton, pokemonButton, runButton, itemButton]


def hideButtons(buttons: list[Button]):
    applyFunctionToObjectInList(l=buttons, func=lambda x: x.hide())


def showButtons(buttons: list[Button]):
    applyFunctionToObjectInList(l=buttons, func=lambda x: x.show())


def hideMainButtons():
    hideButtons(getMainButtons())


def showMainButtons():
    showButtons(getMainButtons())


def spliceTextToNewLines(text: str, maxCharLength: int):
    if text == None:
        return ""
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


def updateUserMoveButtonMap():
    global userMovesButtonMap
    userMovesButtonMap = [
        [userAvailableMoves[0], userAvailableMoves[1]],
        [userAvailableMoves[2], userAvailableMoves[3]],
    ]


def setUserAvailableMoves(moveNames: list[str]):
    global userAvailableMoves
    userAvailableMoves = [moveNames[0], moveNames[1], moveNames[2], moveNames[3]]

    updateUserMoveButtonMap()


def updateUserPokemonButtonMap():
    global userAvailablePokemonButtonMap
    userAvailablePokemonButtonMap = [
        [userAvailablePokemon[0]],
        [userAvailablePokemon[1]],
        [userAvailablePokemon[2]],
        [userAvailablePokemon[3]],
        [userAvailablePokemon[4]],
        [userAvailablePokemon[5]],
    ]


def setUserAvailablePokemon(pokemonNames: list[str]):
    global userAvailablePokemon
    userAvailablePokemon = [
        pokemonNames[0],
        pokemonNames[1],
        pokemonNames[2],
        pokemonNames[3],
        pokemonNames[4],
        pokemonNames[5],
    ]

    updateUserPokemonButtonMap()


def hidePokemonButtons():
    applyFunctionToObjectInList(l=getPokemonButtons(), func=lambda x: x.hide())


def showPokemonButtons():
    refreshPokemonButtons()
    applyFunctionToObjectInList(l=getPokemonButtons(), func=lambda x: x.show())


def hideMoveButtons():
    applyFunctionToObjectInList(l=getMoveButtons(), func=lambda x: x.hide())


def showMoveButtons():
    refreshMoveButtons()
    applyFunctionToObjectInList(l=getMoveButtons(), func=lambda x: x.show())


def clickCurrentButton():
    global buttonClickActive, selectionOption, currentButtonMap, subSelectOption
    if buttonMapsDisabled:
        return None

    if isFullOptionSelected():
        tempSubSel = subSelectOption
        subSelectOption = None

        return OptionSelection(mainOption=mainSelectOption, secondaryOption=tempSubSel)
    else:

        mainChoice = currentButtonMap.getCurrentButton()

        if mainChoice == None:
            return None

        match mainChoice.lower():
            case "fight":
                currentButtonMap = ButtonMap(userMovesButtonMap)
                refreshMoveButtons()
                showMoveButtons()
            case "pokemon":
                currentButtonMap = ButtonMap(userAvailablePokemonButtonMap)
                refreshPokemonButtons()
                showPokemonButtons()
            case "item":
                pass
            case "run":
                exitBattle()

        hideMainButtons()
        # TODO
        # Go to the inner/sub button map of the button selectoin
        # Set a new currentButtonMap

    return None


def getSelectionOption():
    return selectionOption


def clearSelectionOption():
    global selectionOption
    selectionOption = None


def isFullOptionSelected():
    if mainSelectOption != None:
        if subSelectOption != None:
            return True


def getButtonMapsState():
    return buttonMapsDisabled


def enableButtonMaps():
    global buttonMapsDisabled
    buttonMapsDisabled = False
    reloadButtonSelection()


def disableButtonMaps():
    global buttonMapsDisabled
    buttonMapsDisabled = True
    unselectAllButtons()
    updateAllButtons()


def exitBattle():
    # MAKE AN ACTUAL EXIT (TODO)
    sys.exit()


def getMoveButtons():
    return moveButtons


def getPokemonButtons():
    return pokemonButtons


def refreshPokemonButtons():
    global pokemonButtons

    pokemonButtons.clear()

    yOffset, text, spacer, size = 0, None, -100, 0.5

    mapVals = currentButtonMap.getValues()
    xCoord, yCoord = 15, yOffset

    for i in range(6):
        pos = [xCoord, yCoord]

        text = None
        if mainSelectOption.lower() == "pokemon":
            text = mapVals[i]

        pokemonButtons.append(
            Button(
                position=[xCoord, yCoord],
                text=text,
                size=size,
                startSelected=False,
                startHidden=True,
            )
        )

        yCoord += spacer


def refreshMoveButtons():
    global moveButtons

    MOVE_BUTTON_SIZE = 0.5

    moveButtons.clear()
    vals = currentButtonMap.getValues()
    moveNames = [None, None, None, None]
    if mainSelectOption != None:
        if mainSelectOption.lower() == "fight":
            moveNames = [vals[0], vals[1], vals[2], vals[3]]

    moveButtons.append(
        Button(
            position=[15, -230],
            text=moveNames[0],
            size=MOVE_BUTTON_SIZE,
            startHidden=True,
        )
    )
    moveButtons.append(
        Button(
            position=[275, -230],
            text=moveNames[1],
            size=MOVE_BUTTON_SIZE,
            startHidden=True,
        )
    )
    moveButtons.append(
        Button(
            position=[15, -375],
            text=moveNames[2],
            size=MOVE_BUTTON_SIZE,
            startHidden=True,
        )
    )
    moveButtons.append(
        Button(
            position=[275, -375],
            text=moveNames[3],
            size=MOVE_BUTTON_SIZE,
            startHidden=True,
        )
    )


def setCurrentUserPokemon(pokemon):
    global currentUserPokemon
    currentUserPokemon = pokemon


def setCurrentEnemyPokemon(pokemon):
    global currentEnemyPokemon
    currentEnemyPokemon = pokemon


def updateState():
    userTeamText.update()
    enemyTeamText.update()
    userHealthBar.update()
    enemyHealthBar.update()

    userPokemonSprite.update()
    enemyPokemonSprite.update()


def reselectMainOption():
    global mainSelectOption
    currentButtonMap.setPosition([0, 0])
    mainSelectOption = "fight"
    fightButton.select()
    updateAllButtons()


def getUserPokemonDrawInstructions(front: bool, pokemon):
    folderName = str(pokemon.getPokemon().name).lower()
    if front:
        fileName = "front.txt"
    else:
        fileName = "back.txt"

    filePath = projectDirectory + "gameObjects/pokemon/" + folderName + "/" + fileName
    return objectCreator.getInstructionsFromFile(filePath)


def getCurrentUserPokemonDrawInstructions():
    return getUserPokemonDrawInstructions(front=False, pokemon=currentUserPokemon)


def getCurrentEnemyPokemonDrawInstructions():
    return getUserPokemonDrawInstructions(front=True, pokemon=currentEnemyPokemon)


def backToMainSelection(shouldReselectMainOption: bool = True):
    global currentButtonMap, subSelectOption
    currentButtonMap = ButtonMap(map=mainOptionsButtonMap)
    hidePokemonButtons()
    hideMoveButtons()
    unselectAllButtons()
    showMainButtons()

    subSelectOption = None

    if shouldReselectMainOption:
        reselectMainOption()

def disableTitleText():
    global titleText
    titleText.deleteSprite()
    battleSim.deleteSprite()
    pressAToStart.deleteSprite()

def animateSwitchUserPokemon(switchFunc: function):
    STEPS = 30

    for i in range(STEPS):
        newPos = objectCreator.addPositions(userPokemonSprite.position, [-STEPS/2, 0])
        userPokemonSprite.position = newPos
        userPokemonSprite.update()
        time.sleep(0.05)

    switchFunc()

    userPokemonSprite.drawInstructions = getCurrentUserPokemonDrawInstructions()
    userPokemonSprite.updateDrawInstructions(doUpdateDrawInstructions=True)

    for i in range(STEPS):
        newPos = objectCreator.addPositions(userPokemonSprite.position, [STEPS/2, 0])
        userPokemonSprite.position = newPos
        userPokemonSprite.update()
        time.sleep(0.05)

    

def animateSwitchEnemyPokemon(switchFunc: function):
    STEPS = 30
    
    for i in range(STEPS):
        newPos = objectCreator.addPositions(enemyPokemonSprite.position, [STEPS/2, 0])
        enemyPokemonSprite.position = newPos
        enemyPokemonSprite.update()
        time.sleep(0.05)

    switchFunc()

    enemyPokemonSprite.drawInstructions = getCurrentUserPokemonDrawInstructions()
    enemyPokemonSprite.updateDrawInstructions(doUpdateDrawInstructions=True)

    for i in range(STEPS):
        newPos = objectCreator.addPositions(enemyPokemonSprite.position, [-STEPS/2, 0])
        enemyPokemonSprite.position = newPos
        enemyPokemonSprite.update()
        time.sleep(0.05)

# CONSTANTS
spriteIDS = 0
# Button Mappings
mainOptionsButtonMap = [["fight", "pokemon"], ["item", "run"]]

mainSelectOption = None
subSelectOption = None
buttonClickActive = False
selectionOption = None

buttonMapsDisabled = False

userAvailableMoves = [None, None, None, None]
updateUserMoveButtonMap()

userAvailablePokemon = [None, None, None, None, None, None]
updateUserPokemonButtonMap()


def setup():
    global \
        currentCanvas, \
        userHealthBar, \
        projectDirectory, \
        loggerBox, \
        currentButtonMap, \
        mainSelectOption, \
        fightButton, \
        pokemonButton, \
        itemButton, \
        runButton, \
        uiButtons, \
        pokemonButtons, \
        moveButtons, \
        buttonBox, \
        userTeamText, \
        enemyTeamText, \
        enemyHealthBar, \
        userTeamBorder, \
        enemyTeamBorder, \
        userPokemonSprite, \
        enemyPokemonSprite

    projectDirectory = objectCreator.projectDir

    currentCanvas = Canvas()

    currentButtonMap = ButtonMap(map=mainOptionsButtonMap)

    userHealthBar = ProgressBar(
        maxVal=100, prefix="HP ", isUserTeam=True, position=[80, -40]
    )

    enemyHealthBar = ProgressBar(
        maxVal=100, prefix="HP ", isUserTeam=False, position=[-230, 150]
    )

    loggerBox = LoggerBox(None)

    buttonBox = boxOfOutlines(position=[580, 0])

    fightButton = Button(position=[15, -230], text="Fight", size=0.9)

    pokemonButton = Button(position=[275, -230], text="Pokemon", size=0.9)

    itemButton = Button(position=[15, -375], text="Item", size=0.9)

    runButton = Button(position=[275, -375], text="Run", size=0.9)

    userTeamText = TeamMonNameText(pos=[120, -50], userTeam=True)

    enemyTeamText = TeamMonNameText(pos=[-500, 350], userTeam=False)

    userTeamBorder = TeamBorder(pos=[300, -120], flipped=False)
    enemyTeamBorder = TeamBorder(pos=[-290, 250], flipped=True)

    userPokemonSprite = CurrentPokemonSprite(userPokemon=True, pos=[-300, 0])

    enemyPokemonSprite = CurrentPokemonSprite(userPokemon=False, pos=[300, 250])

    pokemonButtons = []
    moveButtons = []

    uiButtons = [
        fightButton,
        pokemonButton,
        itemButton,
        runButton,
    ]

    userTeamBorder.update()
    enemyTeamBorder.update()

    userPokemonSprite.update()
    enemyPokemonSprite.update()

    reselectMainOption()


def earlySetup():
    global projectDirectory, titleText, battleSim, pressAToStart
    projectDirectory = objectCreator.projectDir

    titleText = Sprite(
        name="TitleTextSprite",
        drawInstructions=objectCreator.generateTextInstructions(
            position=[0,175],
            text="Pokemon",
            a="center",
            aTop="center",
            s=2,
            thickness=3
        )
    )

    battleSim = Sprite(
        name="Battle Simulator",
        drawInstructions=objectCreator.generateTextInstructions(
            position=[0,0],
            text="Battle Simulator",
            a="center",
            aTop="center",
            s=0.7,
            thickness=2
        )
    )

    pressAToStart = Sprite(
        name="pressButton",
        drawInstructions=objectCreator.generateTextInstructions(
            position=[0,-225],
            text="- press Q to start -",
            a="center",
            aTop="center",
            s=0.2,
            thickness=4
        )
    )

    pressAToStart.drawSprite()
    battleSim.drawSprite()
    titleText.drawSprite()

def update():
    currentCanvas.update()

    userHealthBar.update()
    enemyHealthBar.update()

    loggerBox.update()
