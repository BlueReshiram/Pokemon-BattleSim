import turtle, os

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
    pass

class canvas():
    def addSprite():
        pass
    def removeSprite():
        pass
    pass

def drawObject(fileDir, t):
    global instructions
    with open(fileDir, "r") as file:
        for line in file:
            proccesedLine = line.strip("\n")
            instruction = list(instructions.keys())[list(instructions.values()).index((proccesedLine[0]))]
            proccesedLine = proccesedLine[1:]

            match instruction:
                case "goto":
                    coords = proccesedLine.split(",")
                    t.goto(float(coords[0]), float(coords[1]))
                case "penup":
                    if proccesedLine=="true":
                        t.penup()
                    elif proccesedLine=="false":
                        t.pendown()
                case "pendown":
                    if proccesedLine=="true":
                        t.pendown()
                    elif proccesedLine=="false":
                        t.penup()                
                case "pensize":
                    pass
                case "pencolor":
                    pass

    screen.update()  

def drawBaseLayer(fileDir):
    drawObject(fileDir, turtle)

def setup():
    global screen, spriteFiles, spriteMainFilePath

    screen = turtle.Screen()
    screen.tracer(0)
    turtle.penup()
    turtle.hideturtle()
    

    spriteFiles = {
        "background" : os.path.join(spriteMainFilePath, "background.txt"),

    }

    drawBaseLayer(spriteFiles.get("background"))




def main():
    setup()

main()
screen.mainloop()
