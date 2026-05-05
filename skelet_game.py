import pygame as pg


pg.init()
screen = pg.display.set_mode((800, 600))
FPS = 60
clock = pg.time.Clock()
x = 400
y = 300
angle = 0
tank_img = pg.image.load("tank.png")
tank_img = pg.transform.scale(tank_img, (50, 50))
last_shot_time = 0
shot_delay = 1000
speed = 5
bullets = []
bullets_speed = 1

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            exit()


    keys = pg.key.get_pressed()

    if keys[pg.K_LEFT]:
        x -= speed
        angle = 90
    if keys[pg.K_RIGHT]:
        x += speed
        angle = 270
    if keys[pg.K_UP]:
        y -= speed
        angle = 0
    if keys[pg.K_DOWN]:
        y += speed
        angle = 180
    if keys[pg.K_SPACE]:
        current_time = pg.time.get_ticks()
        if current_time - last_shot_time > shot_delay:
            bullets.append([x + 25, y + 25, angle])
            last_shot_time = current_time


        bullets = [b for b in bullets if b[1] > 0]


    screen.fill((255, 255, 255))
    rotated_tank = pg.transform.rotate(tank_img, angle)
    screen.blit(rotated_tank, (x, y))

    for b in bullets:
        if b[2] == 0:   b[1] -= bullets_speed
        if b[2] == 180: b[1] += bullets_speed
        if b[2] == 90:  b[0] -= bullets_speed
        if b[2] == 270: b[0] += bullets_speed

        pg.draw.circle(screen, (0, 0, 0), (b[0], b[1]), 5)
    pg.display.flip()
    clock.tick(FPS)



