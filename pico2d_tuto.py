import os
import pico2d
from pico2d import *

open_canvas()
grassImg = load_image('grass.png')
charImg = load_image('character.png')

x = 0
while x < 800:
    clear_canvas_now()
    grassImg.draw(400, 30)
    charImg.draw(x, 90)
    update_canvas()
    x += 5
    delay(0.015)
close_canvas()