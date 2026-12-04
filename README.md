# Pokemon Battle Simulator - Project Overview

The project is for my Intro to Programming final project, and so I decided to make it as hard as possible for myself and limit the libraries I can use to turtle for graphics no libraries that make making a game easier for me (like pygame).

## How to use
As of writing this, you'll need to go into the ```main.py``` after downloading the project, and then change the ```projectDir``` variable to the directory you put the project in. After that it should all work nicely. I will probably try to make a system so this is done automaticly.

## How it was made
It's pretty simple, I first made a system to record turtle commands, like  ```goto(x,y)```, ```penup()```, ```pendown()```, ect in order to be able to save drawings. Then I wrote code to parse this into vertices that can then be processed to do things like changing the size of the image or moving it. From there I drew things like the alphebet and then saved these 'instructions' into text files that could be accessed later. Then I'll do the same for the pokemon and other visual assets. After that it is a matter of writing code for the actual logic of the game and creating a scheduling system for sprites, vfx, ect.

Also, __no AI__ was used to make this project.

## Did I use any premade assets?
I already alluded to this, but no. All the music, sound effects, and visual were made by me. Things like drawing all the Pokemon animations will probably take a long time to do, so that will be interesting.
