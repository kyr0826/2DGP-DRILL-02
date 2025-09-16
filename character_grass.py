from pico2d import *

open_canvas()

grassImg = load_image('grass.png')
charImg = load_image('character.png')

# for c in [(x*100,y*100) for x in range(0,9) for y in range(0,7)]:
#     charImg.draw_now(*c)
# delay(1)

# grassImg.draw_now(400, 30)
# charImg.draw_now(400,90)
# delay(5)

x = 0
while x < 780:
    clear_canvas_now()
    grassImg.draw(400, 30)
    charImg.draw(x, 90)
    update_canvas()
    x += 2
    delay(0.01)

close_canvas()