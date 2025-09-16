from pico2d import *
import math

def SqaureMovement():
    x = 400
    y = 90
    while x < 780:
        clear_canvas_now()
        grassImg.draw(400, 30)
        charImg.draw(x, y)
        update_canvas()
        x += 5
        delay(0.01)

    while y < 555:
        clear_canvas_now()
        grassImg.draw(400, 30)
        charImg.draw(x, y)
        update_canvas()
        y += 5
        delay(0.01)

    while x > 20:
        clear_canvas_now()
        grassImg.draw(400, 30)
        charImg.draw(x, y)
        update_canvas()
        x -= 5
        delay(0.01)

    while y > 90:
        clear_canvas_now()
        grassImg.draw(400, 30)
        charImg.draw(x, y)
        update_canvas()
        y -= 5
        delay(0.01)

    while x < 400:
        clear_canvas_now()
        grassImg.draw(400, 30)
        charImg.draw(x, y)
        update_canvas()
        x += 5
        delay(0.01)

def CircleMovement():
    x = 400
    y = 90
    center = (400, 320)
    deg = 270
    # 90 ~ 550 | 0 ~ 460 | r = 460/2 = 230 | center = (400, 320)
    grassImg.draw(400, 30)
    charImg.draw(*center)
    while deg > -90:
        clear_canvas_now()
        rad = deg/360 * 2 * math.pi
        cx = center[0] + 230 * math.cos(rad)
        cy = center[1] + 230 * math.sin(rad)
        grassImg.draw(400, 30)
        charImg.draw(cx,cy)
        update_canvas()
        deg -= 2
        delay(0.01)

open_canvas()

charImg = load_image('character.png')
grassImg = load_image('grass.png')

charImg.draw_now(400,90)
grassImg.draw_now(400,30)

while True:
    for j in [SqaureMovement, CircleMovement]:
        j()

# close_canvas()