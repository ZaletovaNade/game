import pygame, sys
FPS=90
WIN_W=400
WIN_H=100
Black=(40, 25, 55)
White=(30, 20, 10)
clock = pygame.time.Clock()
sc = pygame.display.set_mode((WIN_W, WIN_H))
r=25
x=0-r
y=WIN_H//2
while 1:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            sys.exit()
    sc.fill(Black)
    pygame.draw.circle(sc, White, (x, y), r)
    pygame.display.update()
    if x >= WIN_W + r:
        x = 0 - r
    else:
        x += 2
    clock.tick(FPS)