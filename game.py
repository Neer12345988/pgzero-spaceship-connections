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

def update():
    pass

pgzrun.go()