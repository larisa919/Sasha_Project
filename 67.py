import random

import pygame
import time
r1=pygame.Rect(200,200,20,100)
window=pygame.display.set_mode((700,500))
r1.bottom=0
y=2

color=[115,100,0]
while True:
    time.sleep(1/60)
    r1.bottom+=y
    if r1.bottom >= 500:
        color = [255, 0, 0]

