import turtle, os, math

def defineGlobalVars():
    global screen, active, objectDirectory, tempFileName, isPenUp, posX, posY, instructions, canvas, mouseDown
    global mouseX, mouseY, projectDir, savedFilesLocalDir, tempFileDir, Constants, turtlePenSize, charecters, currentChar, currentCharIndex
    screen = turtle.Screen()
    canvas = screen.getcanvas()
    active = True
    isPenUp = True
    mouseDown = False
    mouseX = 0
    mouseY = 0
    posX = 0
    posY = 0
    turtlePenSize = 1
    projectDir = os.getcwd() + "/"
    tempFileName = "currentDrawing.txt"
    savedFilesLocalDir = os.path.join(projectDir, "objects/savedFiles/")
    objectDirectory = os.path.join(projectDir, "objects/")
    tempFileDir = os.path.join(objectDirectory, tempFileName)

    charecters = [
        "a", "b", "c", "d", "e", "f", "g", "h", "j", "k", "l", "m", "n", "o", 
        "p", "q", "r", "s", "t", "u", "v", "w", "y", "x", "z", "0", "1", "2",
        "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "G",
        "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U",
        "V", "W", "X", "Y", "Z", ",", "-"
    ]

    currentChar = None
    currentCharIndex = -1

    instructions = {
        "goto" : "a",
        "penup" : "b",
        "pendown" : "c",
        "pensize" : "d",
        "pencolor" : "e"
    }

    Constants = {
        "normalizeDrawingOrigin" : [0,0],
        "normalizeDrawingDist" : 50,
        "textBufferSpace" : 5,
        "charSizeMulti" : 1.5,
        "defualtTextAlignment" : "left",
        "defualtTopTextAligment" : "top",
        "defualtLetterSize" : 1,
        "bigMoveDistance" : 10
    }


# Bounded to the screen click event
def screenClick(x: float, y: float):
    global posX
    global posY
    posX = x
    posY = y
    turtle.goto(x,y)
    if not isPenUp:
        createAndAddInstruction("goto", formatedCoords(x,y))
    screen.update()

def message(string):
    stringg = str(string)
    print("#-----------------#")
    print("\n\n\033[94m\033[4m\033[1m" + stringg + "\033[0m\n\n")
    print("#-----------------#")

#Helper function -- Gets the key name using the value from a dictonary
def getKeyFromVal(dict, val):
    return list(dict.keys())[list(dict.values()).index(val)]

#Helper function -- Formats the code
def formatedCoords(x: float, y: float):
    return str(x)+","+str(y)

#Helper function -- Unformats the code
def formatedCoordsVal(formatedCoords: str):
    return formatedCoords.split(",")

#Helper function -- Gets the distance between two points
def getDistance(point1: list, point2: list):
    distX = (float(point2[0])-float(point1[0]))
    distY = (float(point1[1])-float(point2[1]))
    return math.sqrt(distX**2 + distY**2)

#Combines the two functions
def createAndAddInstruction(instruction, val, file=None):
    addToInstructionsInFile(createInstruction(instruction, val), file=file)

#As it sounds
def clearTempFile():
    with open(tempFileDir, "w") as file:
        file.write("")

#As it sounds
def clearFile(fileDir: str):
    with open(fileDir, "w") as file:
        file.write("")

#Add drawing instructions to a file
def addToInstructionsInFile(instruction: str, file: str =None):
    if file==None:
        fileDir = tempFileDir
    else:
        fileDir = file
    with open(fileDir, "r") as file:
        pastLines = file.read()
    with open(fileDir, "w") as file:
        file.write(pastLines + instruction + "\n")

#Make an instruction from a command and a valule
def createInstruction(instruction: str, val):
    processedInstruction = instruction.strip(" ").lower()
    if processedInstruction in instructions.keys():
        return instructions.get(processedInstruction) + str(val)

#Bound to the mouse lift
def penUp():
    global isPenUp
    turtle.color="red"
    turtle.penup()
    createAndAddInstruction("penup", "true")
    isPenUp = True

#Bound to the mouse down
def penDown():
    global isPenUp
    turtle.color="black"
    turtle.pendown()
    createAndAddInstruction("goto", formatedCoords(posX,posY))
    createAndAddInstruction("pendown", "true")
    isPenUp = False

def getNewTurtle():
    newTurtle = turtle.Turtle()
    newTurtle.hideturtle()
    newTurtle.penup()
    newTurtle.color("black")
    newTurtle.goto(0,0)
    return newTurtle

#Draw using instruction in list format
def drawWithInstructions(instructions, t: turtle.Turtle=None, clearTurtle: bool=False):
    tDraw = t

    if t==None:
        tDraw = turtle

    tDraw.penup()
    tDraw.pensize(1)

    if clearTurtle:
        tDraw.clear()

    for fullInstruction in instructions:
        instruction = fullInstruction[0] #Instruction is something like "goto"
        command = fullInstruction[1] #Command is something like (1,2) or True, the value
        match instruction:
            case "goto":
                coords = command.split(",")
                tDraw.goto(float(coords[0]), float(coords[1]))
            case "penup":
                if command.lower()=="true":
                    tDraw.penup()
                elif command.lower()=="false":
                    tDraw.pendown()
            case "pendown":
                if command.lower()=="true":
                    tDraw.pendown()
                elif command.lower()=="false":
                    tDraw.penup()                
            case "pensize":
                tDraw.pensize(int(command))
            case "pencolor":
                pass


    turtle.update()

#Draws object using a file instead of instruction list
def drawObject(offset: list=None, file: str=None, clearTurtle: bool=False, t: turtle.Turtle=None):
    global instructions

    tDraw = t

    if t==None:
        tDraw = turtle

    tDraw.penup()
    tDraw.pensize(1)

    if clearTurtle:
        tDraw.clear()

    if file != None:
        fileDir = file
    else:
        fileDir = tempFileDir

    if offset != None:
        offsetX = offset[0]
        offsetY = offset[1]
    else:
        offsetX = 0
        offsetY = 0

    with open(fileDir, "r") as f:
        for line in f:
            proccesedLine = line.strip("\n")
            instruction = getKeyFromVal(instructions, proccesedLine[0])
            proccesedLine = proccesedLine[1:]

            match instruction:
                case "goto":
                    coords = proccesedLine.split(",")
                    tDraw.goto(float(coords[0]) + offsetX, float(coords[1]) + offsetY)
                case "penup":
                    if proccesedLine.lower()=="true":
                        tDraw.penup()
                    elif proccesedLine.lower()=="false":
                        tDraw.pendown()
                case "pendown":
                    if proccesedLine.lower()=="true":
                        tDraw.pendown()
                    elif proccesedLine.lower()=="false":
                        tDraw.penup()                
                case "pensize":
                    tDraw.pensize(int(proccesedLine))
                case "pencolor":
                    pass


    turtle.update()

# DECAPRETATED :
# ----------------------------------------------------------------------------
# I tried to use these methods (which I didn't write myself) to get my drawing 
# engine to let me hold my mouse down, but it didn't work. If I ever want to use them they might 
# be useful so I am keeping them here. 
def mousePressDown(event):
    print("Mouse down EVENT")
    global mouseDown, mouseX, mouseY
    mouseX = event.x - (screen.window_width() // 2)
    mouseY = (screen.window_height() // 2) - event.y
    mouseDown = True
def mousePressUp(event):
    print("Mouse up EVENT")
    global mouseDown, mouseX, mouseY
    mouseX = event.x - (screen.window_width() // 2)
    mouseY = (screen.window_height() // 2) - event.y
    mouseDown = False
# ----------------------------------------------------------------------------------------

#Bound to a key, the method saves a file's contents
def saveFileKeyBinding():
    saveFileContents(getTempFileContents())

#Writes instructions to a file (uses a file format of instructions)
def saveFileContents(instructionFile: str, name: str=None):
    global savedFilesLocalDir
    if name != None:
        fileName = name
    else:
        savedFiles = os.listdir(savedFilesLocalDir)
        index = 0
        while True:
            index += 1
            fileName = "savedFile" + str(index) + ".txt"
            if not (fileName in savedFiles):
                break
        with open(os.path.join(savedFilesLocalDir, fileName), "w") as file:
            file.write(instructionFile)

#Get the temporary "currentDrawing.txt" file contents.
def getTempFileContents():
    with open(tempFileDir, "r") as file:
        return file.read()



#Gets the verticies from an instruction file
def getVerticiesFromFile(fileDir: str=None):
    fileDirectory = fileDir
    verticies = []
    if fileDir==None:
        fileDirectory = tempFileDir
    with open(fileDirectory, "r") as fileContents:
        for l in fileContents:
            line = l.strip("\n")
            instruction = getKeyFromVal(instructions, line[0])
            if instruction=="goto":
                coords = line[1:].split(",")
                verticies.append([float(coords[0]), float(coords[1])])

    return verticies

#Gets the verticies from an instruction list
def getVerticiesFromInstructions(fileInstructions: list):
    verticies = []
    for line in fileInstructions:
        instruction = str(line[0]).strip("\n")
        val = str(line[1]).strip("\n")
        if instruction =="goto":
            coords = val.split(",")
            verticies.append([
                float(coords[0]), 
                float(coords[1])
            ])


    return verticies

#Takes a list of instrucitons and updates corresponding verticies
def updateVerticiesInInstructions(instructions: list, verticies: list):
    writeInstructions = []
    vertexIndex = 0
    for instruction in instructions:
        command = instruction[0]
        val = instruction[1]
        if command=="goto":
            val = formatedCoords(
                float(round(verticies[vertexIndex][0])), 
                float(round(verticies[vertexIndex][1]))
            )
            vertexIndex += 1

        writeInstructions.append([command, val])

    return writeInstructions

#Takes a file and updates corresponding verticies
def updateVerticiesInFile(verticies: list, fileDir: str=None):
    fileDirectory = fileDir
    writeInstructions = []
    vertexIndex = 0
    if fileDir==None:
        fileDirectory = tempFileDir
    with open(fileDirectory, "r") as fileContents:
        for l in fileContents:
            line = l.strip("\n")
            instruction = getKeyFromVal(instructions, line[0])
            line = line[1:]

            if instruction=="goto":
                line = formatedCoords(
                    float(round(verticies[vertexIndex][0])), 
                    float(round(verticies[vertexIndex][1]))
                )
                vertexIndex += 1

            writeInstructions.append([instruction, line])

    writeInstructionsToFile(
        writeInstructions,
        fileDirectory
    )

#Writes an instruction list to a file
def writeInstructionsToFile(instructions: list, fileDir: str, doClearFile: bool=True):
    if doClearFile == True:
        clearFile(fileDir)
    for instruction in instructions:
        createAndAddInstruction(
            instruction[0],
            instruction[1],
            fileDir
        )

#Normalizes the vertices (and I didn't search up the math for this)
def normalizeVerticies(verticies: list, origin: list, targetDist: float):
    pointMaxDist = -1.0
    denominator = 1.0
    normalizedVerticies = []
    for point in verticies:
        dist = getDistance(point, origin)
        if pointMaxDist < dist:
            pointMaxDist = dist

    denominator = pointMaxDist/targetDist

    for point in verticies:
        normalizedVerticies.append([
            float(point[0])/denominator,
            float(point[1])/denominator
        ])

    return normalizedVerticies

#Gets the width of verticies
def getVerticiesWidth(verticies: list):
    leftMostVertex = math.inf
    rightMostVertex = -math.inf
    for vertex in verticies:
        if vertex[0] < leftMostVertex:
            leftMostVertex = vertex[0]
        if vertex[0] > rightMostVertex:
            rightMostVertex = vertex[0]

    return abs(rightMostVertex-leftMostVertex)

def getVerticiesHeight(verticies: list):
    topMostVertex = -math.inf
    bottemMostVertex = math.inf
    for vertex in verticies:
        if vertex[1] > topMostVertex:
            topMostVertex = vertex[1]
        if vertex[1] < bottemMostVertex:
            bottemMostVertex = vertex[1]

    return abs(topMostVertex-bottemMostVertex)

#Gets the width of a drawing from a file
def getDrawingWidthFromFile(fileDir: str):
    return getVerticiesWidth(getVerticiesFromFile(fileDir))

#Gets the width of a drawing from instructions
def getDrawingWidthFromInstructions(instructions: list):
    return getVerticiesWidth(getVerticiesFromInstructions(instructions))

def getDrawingHeightFromInstructions(instructions: list):
    return getVerticiesHeight(getVerticiesFromInstructions(instructions))

def getDrawingHeightFromFile(fileDir: str):
    return getVerticiesHeight(getVerticiesFromFile(fileDir))

#Gets file path of a letter file: a, b, c, ect
def getCharecterFileDir(char: str):
    textDir = projectDir + "gameObjects/text/"
    if char == " ":
        return textDir + "letterSPACE.txt"
    if char == "":
        return textDir + "letter.txt"

    if char.isalpha() and char==char.upper():
        return textDir + "letterC" + char + ".txt"
    
    return textDir + "letter" + char.upper() + ".txt"

#Gets instructions from a file
def getInstructionsFromFile(fileDir: str):
    fileInstructions = []
    with open(fileDir, "r") as f:
        for line in f:
            proccesedLine = line.strip("\n")
            fileInstructions.append([
                getKeyFromVal(dict=instructions, val=proccesedLine[0]),
                proccesedLine[1:]
            ])

    return cleanUpInstructions(fileInstructions)

def getInstructionsFromFileList(fileList: list):
    fileInstructions = []
    for line in fileList:
        proccesedLine = line.strip("\n")
        fileInstructions.append([
            getKeyFromVal(dict=instructions, val=proccesedLine[0]),
            proccesedLine[1:]
        ])

    return cleanUpInstructions(fileInstructions)

def cleanUpInstructions(instructions: list):
    cleanInstructions = []
    for instruction in instructions:
        cleanInstructions.append([
            instruction[0].strip("\n"),
            instruction[1].strip("\n")
        ])

    return cleanInstructions

#Resizes verticies
def resizeVerticies(verticies: list, origin: list, size: float):
    newVerticies = []

    originalVertexWidth = (getVerticiesWidth(verticies))

    for point in verticies:
        newX = (point[0]-origin[0])*size + origin[0]
        newY = (point[1]-origin[1])*size + origin[1]
        newVerticies.append([newX, newY])


#    for i in range(len(verticies)):
#        message("Original: " + str(originalVertexWidth) + "\nNew: " + str(getVerticiesWidth(newVerticies)))

    return newVerticies

#Resizes a drawing from instructions then returns new instructions
def resizeDrawingFromInstructions(instructions: list, dilationScale: float, origin: list):
    resizedVerticies = resizeVerticies(
        verticies=getVerticiesFromInstructions(instructions), 
        size=dilationScale, 
        origin=origin
    )


    updatedInstructions = updateVerticiesInInstructions(
        instructions=instructions, 
        verticies=resizedVerticies
    )

    return updatedInstructions

#Adds an offset to verticies
def offsetVerticies(verticies: list, offset: list):
    newVerticies = []
    for point in verticies:
        newVerticies.append([
            point[0] + offset[0],
            point[1] + offset[1]
        ])

    return newVerticies

#Adds an offset to all verticies in a drawing instruction
def offsetDrawingInstructions(instructions: list, offset: list):
    verticies = getVerticiesFromInstructions(instructions)
    newVerticies = offsetVerticies(verticies, offset)

    return updateVerticiesInInstructions(verticies=newVerticies, instructions=instructions)

#Draws text onto the screen
def drawText(
        position: list, #Position of text
        text: str, # Text
        buff: float=None, #Buffer between letters
        s: float=None, #Size
        a:str =None #Alignment
    ):

    drawWithInstructions(
        generateTextInstructions(
            position,
            text,
            buff,
            s,
            a
        )
    )
    
def generateTextInstructions(  
        position: list, #Position of text
        text: str, # Text
        buff: float=None, #Buffer between letters
        s: float=None, #Size
        a:str =None, #Alignment
        aTop: str=None, # Top Aligment
        thickness: int=1
    ):
    textDrawInstructions = []
    letters = list(text)
    xCenter = position[0]
    yCenter = position[1]
    if a==None:
        alignment = Constants.get("defualtTextAlignment")
    else:
        alignment = a
    if aTop==None:
        topAligment = Constants.get("defualtTopTextAligment")
    else:
        topAligment = aTop
    if s != None:
        size = s
    else:
        size = Constants.get("defualtLetterSize")
    if buff != None:
        bufferSpace = buff*size
    else:
        bufferSpace = Constants.get("textBufferSpace")*size

    letterWidthTotal = 0
    drawInstructionsList = []
    letterWidthsList = []
    for index, letter in enumerate(letters):

        letterFile = getCharecterFileDir(letter)

        try:
            letterInstruction = getInstructionsFromFile(letterFile)
        except:
            letterInstruction = getInstructionsFromFile(getCharecterFileDir(" "))

        #Resizes the drawing to match the size parameter
        drawInstructionsList.append(resizeDrawingFromInstructions(
            dilationScale=size, 
            instructions=letterInstruction,
            origin=[0,0]
        ))
        
        #Calculates the letter size based on the new instructions
        letterWidthsList.append(getDrawingWidthFromInstructions(drawInstructionsList[index]))
        letterWidthTotal += letterWidthsList[index]


    totalXDist = letterWidthTotal+(len(letters)-1)*bufferSpace
    
    if alignment.lower().strip(" ")=="center":
        startingX = xCenter - totalXDist/2 + bufferSpace/2
    elif alignment.lower().strip(" ")=="right":
        startingX = xCenter - totalXDist
    else:
        startingX = xCenter

    #Draws each letter
    for index, letter in enumerate(letters):
        #Grabs the drawing to match the size parameter
        drawInstructions = drawInstructionsList[index]
        
        #Grabs the letter size based on the new instructions
        letterWidth = letterWidthsList[index]

        #Spacing so letters don't overlap
        startingX += letterWidth/2 + bufferSpace

        #Offsets the drawing
        offset = [startingX, yCenter]
        offsetedInstructions = offsetDrawingInstructions(
            instructions=drawInstructions, 
            offset=offset
        )

        #Draws the letter
        for instruction in offsetedInstructions:
            textDrawInstructions.append(instruction)

        #Spacing so letters don't overlap
        startingX += letterWidth/2 + bufferSpace

    if topAligment == "top":
        textDrawInstructions = offsetDrawingInstructions(
            instructions=textDrawInstructions, 
            offset=[0,(-getDrawingHeightFromInstructions(textDrawInstructions))/2])
    elif topAligment == "bottom":
        textDrawInstructions = offsetDrawingInstructions(
            instructions=textDrawInstructions, 
            offset=[0,(getDrawingHeightFromInstructions(textDrawInstructions))/2])

    textDrawInstructions.insert(0, ["pensize", str(thickness)])
    textDrawInstructions.insert(0, ["penup", "true"])

    return textDrawInstructions

def addPositions(pos1: list[float], pos2: list[float]):
    return [pos1[0]+pos2[0], pos1[1]+pos2[1]]

#Normalize a drawing (will mostly be used in object creation)
def normalizeDrawingFromFile(
        o: list=None, #Origin
        d: float=None, #Target Distance
        f: str=None #File directory for normlization
    ):
    if f==None:
        file = tempFileDir
    else:
        file = f
    if o==None:
        origin = Constants.get("normalizeDrawingOrigin")
    else:
        origin = o

    if d==None:
        targetDist = Constants.get("normalizeDrawingDist")
    else:
        targetDist = d

    normalizedVerticies = normalizeVerticies(getVerticiesFromFile(file), origin, targetDist)
    updateVerticiesInFile(normalizedVerticies)

def normalizeDrawingButtonBinding():
    normalizeDrawingFromFile()
    drawObject(clearTurtle=True)

def dilateTempFile(scale: float):
    originalDrawingInsructions = getInstructionsFromFile(tempFileDir)
    resizedDrawingInstructions = resizeDrawingFromInstructions(
        instructions=originalDrawingInsructions,
        dilationScale=scale,
        origin=[0,0]
        )
    
    writeInstructionsToFile(
        instructions=resizedDrawingInstructions,
        doClearFile=True,
        fileDir=tempFileDir
        )

    drawObject(clearTurtle=True)

def generateFillRectInstructions(
        leftBottemCorner: list[float], 
        topRightCorner: list[float], 
        density: float, 
        hasEdges: bool=True,
        returnInstructions: bool=True,
        edgeThickness: int=1
    ):

    rectInsructions = []

    d = density
    if density > 1.0:
        d = 1
    if density <= 0.0:
        d = 0.0

    rectInsructions.append(createInstruction(instruction="penup", val=True))

    rectInsructions.append(
        createInstruction(
            instruction="goto", 
            val=arrToFormatedCoords(leftBottemCorner)
    ))

    if hasEdges:
        rectInsructions.append(createInstruction(instruction="pensize", val=edgeThickness))
        rectInsructions.append(createInstruction(instruction="pendown", val=True))
        rectInsructions.append(createInstruction(instruction="goto", val=formatedCoords(
            leftBottemCorner[0],
            topRightCorner[1]
        )))

        rectInsructions.append(createInstruction(
            instruction="goto", 
            val=arrToFormatedCoords(topRightCorner)
        ))

        rectInsructions.append(createInstruction(instruction="goto", val=formatedCoords(
            topRightCorner[0],
            leftBottemCorner[1]
        )))

        rectInsructions.append(
            createInstruction(
                instruction="goto", 
                val=arrToFormatedCoords(leftBottemCorner)
        ))

        rectInsructions.append(createInstruction(instruction="penup", val=True))

    rectInsructions.append(createInstruction(instruction="pensize", val=1))

    if d==0.0:
        if returnInstructions:
            return getInstructionsFromFileList(rectInsructions)
        else:
            return rectInsructions

    #Verticle Lines
    for i in range(round((topRightCorner[0] - leftBottemCorner[0]) * d)):
        pos = [leftBottemCorner[0] + (i/(d)), leftBottemCorner[1]]
        rectInsructions.append(createInstruction(instruction="goto", val=arrToFormatedCoords(pos)))
        rectInsructions.append(createInstruction(instruction="pendown", val=True))
        rectInsructions.append(createInstruction(instruction="goto", val=formatedCoords(
            pos[0],
            topRightCorner[1]
        )))
        rectInsructions.append(createInstruction(instruction="penup", val=True))

    #Horizontal Lines
    for i in range(round((topRightCorner[1] - leftBottemCorner[1]) * d)):
        pos = [leftBottemCorner[0], leftBottemCorner[1] + (i/(d))]
        rectInsructions.append(createInstruction(instruction="goto", val=arrToFormatedCoords(pos)))
        rectInsructions.append(createInstruction(instruction="pendown", val=True))
        rectInsructions.append(createInstruction(instruction="goto", val=formatedCoords(
            topRightCorner[0],
            pos[1]
        )))
        rectInsructions.append(createInstruction(instruction="penup", val=True))

    if returnInstructions:
        return getInstructionsFromFileList(rectInsructions)
    
    else:
        return rectInsructions

    
            
def arrToFormatedCoords(ls: list[float]):
    return formatedCoords(ls[0], ls[1])

def increaseTempFileSize():
    dilateTempFile(1.1)

def decreaseTempFileSize():
    dilateTempFile(0.9)

#Normalize a drawinging's instructions
def normalizeDrawingFromInstructions(
        instructions: list, #Instructions for normilization
        o: list=None, #Origin
        d: float=None, #Target Distance
    ):
    if o==None:
        origin = Constants.get("normalizeDrawingOrigin")
    else:
        origin = o

    if d==None:
        targetDist = Constants.get("normalizeDrawingDist")
    else:
        targetDist = d

    normalizedVerticies = normalizeVerticies(
        verticies=getVerticiesFromInstructions(instructions),
        origin=origin,
        targetDist=targetDist
    )

    updatedInstructions = updateVerticiesInInstructions(normalizedVerticies)

    return updatedInstructions

def refreshObject():
    drawObject(clearTurtle=True)

def moveTempFile(direction: list[int], magnitude: float=1):
    offsetedInstructions = offsetDrawingInstructions(
        instructions=getInstructionsFromFile(tempFileDir),
        offset=[direction[0] * magnitude, direction[1] * magnitude] 
    )

    writeInstructionsToFile(instructions=offsetedInstructions, fileDir=tempFileDir)

    drawObject(clearTurtle=True)

def removeLatestInstructionFromFile(fDir: str=None):
    if fDir==None:
        dir = tempFileDir
    else:
        dir = fDir
    fileInstructions = getInstructionsFromFile(dir)
    if len(fileInstructions) == 0:
        return False
    fileInstructions.pop()
    writeInstructionsToFile(fileDir=dir, doClearFile=True, instructions=fileInstructions)
    return True

def moveTempFileLeftButtonBinding():
    moveTempFile([-1, 0])

def moveTempFileRightButtonBinding():
    moveTempFile([1, 0])

def moveTempFileUpButtonBinding():
    moveTempFile([0, 1])

def moveTempFileDownButtonBinding():
    moveTempFile([0, -1])

def bigMoveTempFileLeftButtonBinding():
    moveTempFile([-1, 0], Constants.get("bigMoveDistance"))

def bigMoveTempFileRightButtonBinding():
    moveTempFile([1, 0], Constants.get("bigMoveDistance"))

def bigMoveTempFileUpButtonBinding():
    moveTempFile([0, 1], Constants.get("bigMoveDistance"))

def bigMoveTempFileDownButtonBinding():
    moveTempFile([0, -1], Constants.get("bigMoveDistance"))

def undoButtonBinding():
    removeLatestInstructionFromFile()
    drawObject(clearTurtle=True)

def increasePensize():
    global turtlePenSize
    turtlePenSize += 1
    createAndAddInstruction(instruction="pensize", val=turtlePenSize)
    turtle.pensize(turtlePenSize)
def decreasePenSize():
    global turtlePenSize
    if turtlePenSize > 1:
        turtlePenSize -= 1
        createAndAddInstruction(instruction="pensize", val=turtlePenSize)
    turtle.pensize(turtlePenSize)

def nextChar():
    global currentCharIndex, currentChar
    currentCharIndex += 1

    currentChar = charecters[currentCharIndex]

    writeInstructionsToFile(
        fileDir=tempFileDir, 
        doClearFile=True, 
        instructions=getInstructionsFromFile(
            fileDir=getCharecterFileDir(currentChar)
        ))

    drawObject(clearTurtle=True)

def saveCurrentChar():
    writeInstructionsToFile(
        fileDir=getCharecterFileDir(currentChar),
        doClearFile=True,
        instructions=getInstructionsFromFile(fileDir=tempFileDir)
    )

#Main setup method
def setup(
        screenSize: list = [1200,900],
        doClearTempFile: bool=True, #Should it clear the temp file
        doTestingSetup: bool=False, #Should run testing operations
        doBindDrawings: bool=False #Should the functions be binded
    ):

    #Vars
    defineGlobalVars()

    #Turtle Config
    turtle.penup()
    turtle.clear()
    turtle.hideturtle()
    screen.tracer(0)
    screen.setup(screenSize[0], screenSize[1])

    root = screen.getcanvas().winfo_toplevel()
    root.resizable(False, False)

    #Bindings
    if doBindDrawings:
        screen.onclick(screenClick)
        screen.onkey(penUp, "q")
        screen.onkey(penDown, "e")
        screen.onkey(refreshObject, "k")
        screen.onkey(saveFileKeyBinding, "f")
        screen.onkey(normalizeDrawingButtonBinding, "r")
        screen.onkey(increaseTempFileSize, "c")
        screen.onkey(decreaseTempFileSize, "z")
        screen.onkey(moveTempFileRightButtonBinding, "d")
        screen.onkey(moveTempFileLeftButtonBinding, "a")
        screen.onkey(moveTempFileUpButtonBinding, "w")
        screen.onkey(moveTempFileDownButtonBinding, "s")
        screen.onkey(bigMoveTempFileUpButtonBinding , "y")
        screen.onkey(bigMoveTempFileLeftButtonBinding , "g")
        screen.onkey(bigMoveTempFileDownButtonBinding , "h")
        screen.onkey(bigMoveTempFileRightButtonBinding , "j")
        screen.onkey(undoButtonBinding, "x")
        screen.onkey(increasePensize, "u")
        screen.onkey(decreasePenSize, "i")
        screen.onkey(nextChar, "v")
        screen.onkey(saveCurrentChar, "h")




    if doClearTempFile:
        clearTempFile()

    if doTestingSetup:
        testingSetup()


    turtle.listen()

def horizontalFlipInstructionsAroundOrigin(instructions: list):
    verticies = getVerticiesFromInstructions(instructions)
    newVerticies = []
    for vertex in verticies:
        newVerticies.append([
            -vertex[0],
            vertex[1]
        ])


    return updateVerticiesInInstructions(instructions=instructions, verticies=newVerticies)

def createRectCoords(bottemLeftCoords: list[float], width: float, height: float):
    return [bottemLeftCoords, addPositions(bottemLeftCoords, [width, height])]

def combineDrawInstructions(instruction1: list, instruction2: list):
    fullList = []
    for item in instruction1:
        fullList.append(item)

    for item in instruction2:
        fullList.append(item)

    return fullList

def testingSetup():
    message("Program Starting")

    turtle.showturtle()

    testTurtle = turtle.Turtle()
    testTurtle.clear()
    testTurtle.penup()
    testTurtle.goto(0,0)
    testTurtle.color("blue")
    distance = Constants.get("normalizeDrawingDist")
    testTurtle.goto(distance, 0)
    testTurtle.pendown()
    circleRefinementMulti = 3
    for i in range(round(100 * circleRefinementMulti)):
        percent = i/(100 * circleRefinementMulti)
        angle = 2 * math.pi * percent
        testTurtle.goto(distance * math.cos(angle), distance * math.sin(angle))

    testTurtle.penup()

    testTurtle.goto(0,-distance)
    testTurtle.pendown()
    testTurtle.heading = 0
    testTurtle.forward(100)
    testTurtle.backward(200)
    testTurtle.penup()

    testTurtle.goto(0,0)
    testTurtle.shape("circle")
    testTurtle.shapesize(0.25)


"""
    #Test using draw text
    drawText(
        text="testing text", 
        position=[-100,-50], 
        a="left",
        s=0.3
    ) 

    drawText(
        text="different sized",
        position=[-200,100],
        a="center"
    )

    drawText(
        text="Some text is here",
        position=[-400,-200],
        a="left",
        s=0.5
    )
"""

def start():
    pass

def main():

    setup(
        doClearTempFile=True,
        doTestingSetup=True,
        doBindDrawings=True
    )


    #Main Loop
    while True:
        turtle.listen()
        turtle.update()

if __name__ == "__main__":
    main()