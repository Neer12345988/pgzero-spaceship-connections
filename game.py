import pgzrun
from random import randint
from time import time

WIDTH = 800
HEIGHT = 600
TITLE = "Connect the spaceships"

spaceships = []
lines = []

current_spaceship = 0
start_time = 0
total_time = 0
num_spaceships = 10

def create_spaceships():
    global start_time
    for i in range(10):
        spaceship = Actor("spaceship")
        spaceship.pos = randint(40, WIDTH - 40), randint(40, HEIGHT - 40)
        spaceships.append(spaceship)

    start_time = time()

create_spaceships()

def draw():
    global total_time
    screen.blit("bg", (0, 0))
    i = 1
    for spaceship in spaceships:
        spaceship.draw()
        screen.draw.text(str(i), (spaceship.pos[0], spaceship.pos[1] + 40))
        i += 1
    for line in lines:
        screen.draw.line(line[0], line[1], ("green"))
    if current_spaceship < num_spaceships:
        total_time = time() - start_time
        screen.draw.text(f"Time: {round(total_time, 1)}", (10, 10), fontsize = 30)
    else:
        screen.draw.text(f"Time: {round(total_time, 1)}", (10, 10), fontsize = 30)

def update():
    pass

def on_mouse_down(pos):
    global current_spaceship, lines
    if current_spaceship < num_spaceships:
        if spaceships[current_spaceship].collidepoint(pos):
            if current_spaceship > 0:
                lines.append((spaceships[current_spaceship - 1].pos, spaceships[current_spaceship].pos))
            current_spaceship += 1
        else:
            lines = []
            current_spaceship = 0

pgzrun.go()