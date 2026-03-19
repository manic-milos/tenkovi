import pygame as pg
import random
import math



pg.init()

WIDTH, HEIGHT = 800, 600
screen = pg.display.set_mode((WIDTH, HEIGHT))

points = [(0, WIDTH)]
step = 20
pomeraj=random.randint(0,100)
tenk1x=random.randint(0, WIDTH//2-20)
tenk2x=random.randint(WIDTH//2-20, WIDTH)
tenk1 = (tenk1x, 50, 40, 30)
tenk2 = (tenk2x, 50, 40, 30)
for x in range(0, WIDTH + step, step):
    y = 320 \
    + math.sin(x * 0.01+pomeraj) * 60 \
    + math.sin(x * 0.03+pomeraj) * 20 \
    + random.randint(-5,5)
    points.append((x, y))
    if(tenk1[0]>x and tenk1[0]<x+step):
        tenk1 = (tenk1x, y-10, 40, 30)
        
    if(tenk2[0]>x and tenk2[0]<x+step):
        tenk2 = (tenk2x, y-10, 40, 30)

PI = 3.141592

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    # mis
    mx, my = pg.mouse.get_pos()
    tx, ty, tw, th = tenk1
    ugao = math.atan2(my - ty + th/2,
                    mx - tx + tw/2) 

    points.append((WIDTH, HEIGHT))

    pg.draw.polygon(screen, (0, 200, 0), points)


    pg.draw.rect(screen, (255, 0, 0), tenk1)
    pg.draw.rect(screen, (255, 0, 0), tenk2)

    # cev
    pg.draw.line(screen, (128, 128, 128), (tx+tw/2, ty+th/2),
                (tx+tw/2 + 30 * math.cos(ugao), ty+th/2 + 30 * math.sin(ugao)), width = 5)
    
    # pg.draw.arc(screen, (255, 255, 255), (, 0, 300, 600), 0, PI)


    pg.display.update()
    screen.fill((135,206,235)) # refaktor, crtanje treba da bude sve u jednom delu

pg.quit()
