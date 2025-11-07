import pygame, sys, random
from os import path
FPS=60
WIN_W=480
WIN_H=600
Black=(0, 0, 0)
White=(255, 255, 255)
Red=(255, 0, 0)
YELLOW=(140, 100, 100)
img_dir = path.join(path.dirname(__file__), "img")
score=0
snd_dir=path.join(path.dirname(__file__), "snd")


pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIN_W, WIN_H))
pygame.display.set_caption("Шутер!")
clock = pygame.time.Clock()

font_name = pygame.font.match_font("arial")
def draw_text(surf, text, size, x, y):
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, White)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surf.blit(text_surface, text_rect)
    
def draw_texta (surf, text, size, x, y):
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, White)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surf.blit(text_surface, text_rect)

def newmob():
    m = Mob()
    all_sprites.add(m)
    mobs.add(m)
    
def draw_shield_bar(surf, x, y, pct):
    if pct < 0:
        pct = 0
    BAR_LENGTH = 150
    BAR_HEIGHT = 10
    fill = (pct / 150) * BAR_LENGTH
    outlane_rect = pygame.Rect(x, y, BAR_LENGTH, BAR_HEIGHT)
    fill_rect = pygame.Rect(x, y, fill, BAR_HEIGHT)
    pygame.draw.rect(surf, Red, fill_rect)
    pygame.draw.rect(surf, White, outlane_rect, 2)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = player_img
        
        self.rect = self.image.get_rect()
        self.rect.centerx = WIN_W / 2
        self.rect.bottom = WIN_H - 10
        self.speedx = 0
        self.speedy = 0
        self.radius=20
        pygame.draw.circle(self.image, Red, self.rect.center, self.radius)
        self.shield=150
        
        self.shde=100
        self.lafsh=pygame.time.get_ticks()
        
    def update(self):
        self.speedx = 0
        self.speedy = 0
        keystate = pygame.key.get_pressed()
        if keystate[pygame.K_a]:
            self.speedx = -5
        if keystate[pygame.K_d]:
            self.speedx = 5
        if keystate[pygame.K_w]:
            self.speedy = -5
        if keystate[pygame.K_s]:
            self.speedy = 5
        if keystate[pygame.K_SPACE]:
            self.shoot()
            
        self.rect.x += self.speedx
        self.rect.y += self.speedy
        if self.rect.right > WIN_W:
            self.rect.right = WIN_W
        if self.rect.left <0:
            self.rect.left = 0
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > WIN_H:
            self.rect.bottom = WIN_H
        
        
        
    def shoot(self):
        time=pygame.time.get_ticks()
        if time -self.lafsh > self.shde:
            self.lafsh=time
        
            bullet = Bullet(self.rect.centerx, self.rect.top)
            all_sprites.add(bullet)
            bullets.add(bullet) 
            shoo_s.play()


class Mob(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image_orig = random.choice(meteor_imgs)
        
        self.image = self.image_orig.copy()
        self.rect = self.image.get_rect()
        
        self.rect.x = random.randrange(WIN_H - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.speedy = random.randrange(1, 8)
        self.speedx = random.randrange(-3, 3)
        self.radius = int(self.rect.width *.9 / 2)
        pygame.draw.circle(self.image, Red, self.rect.center, self.radius)
        
        self.rot = 0
        self.rot_speed = random.randrange(-8, 8)
        self.last_update = pygame.time.get_ticks()

    def update(self):
        self.rotate()
        self.rect.x += self.speedx
        self.rect.y += self.speedy
        if self.rect.top > WIN_H + 10 or self.rect.left < -25 or self.rect.right > WIN_H + 20:
            self.rect.x = random.randrange(WIN_H - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            self.speedy = random.randrange(1, 8)

    def rotate(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > 20:
            self.last_update = now
            self.rot = (self.rot + self.rot_speed) % 360
            new_image = pygame.transform.rotate(self.image_orig, self.rot)
            old_center = self.rect.center
            self.image = new_image
            self.rect = self.image.get_rect(center=old_center)
            self.rect.center = old_center

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = bullet_img
        self.rect = self.image.get_rect()
        self.rect.bottom = y
        self.rect.centerx = x
        self.speedy = -10

    def update(self):
        self.rect.y += self.speedy
        if self.rect.bottom < 0:
            self.kill()

class Explosion(pygame.sprite.Sprite):
    def __init__(self, center, size):
        pygame.sprite.Sprite.__init__(self)
        self.size = size
        self.image = expl[self.size][0]
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.frame = 0
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 50
    
    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_rate:
            self.last_update = now
            self.frame += 1
            if self.frame == len(expl[self.size]):
                self.kill()
            else:
                center = self.rect.center
                self.image = expl[self.size][self.frame]
                self.rect = self.image.get_rect()
                self.rect.center = center

player_img = pygame.image.load(path.join(img_dir, "playerShip1_orange.png")).convert_alpha()
meteor_img = pygame.image.load(path.join(img_dir, "meteorBrown_med1.png")).convert_alpha()
bullet_img = pygame.image.load(path.join(img_dir, "laserRed16.png")).convert_alpha()
meteor_list = ["meteorBrown_big1.png","meteorBrown_big2.png","meteorBrown_big3.png","meteorBrown_big4.png","meteorBrown_med1.png",
"meteorBrown_med2.png","meteorBrown_small1.png","meteorBrown_small2.png","meteorBrown_tiny1.png","meteorBrown_tiny2.png"]
meteor_imgs=[]
expl= {"sm":[], "big":[], "player":[]}
for i in range (9):
    filename = f"regularExplosion0{i}.png"
    img = pygame.image.load(path.join(img_dir, filename)).convert_alpha()
    img_lg = pygame.transform.scale(img, (75, 75))
    expl["big"].append(img_lg)
    img_sm = pygame.transform.scale(img, (32,32))
    expl["sm"].append(img_sm)
    filename = f"sonicExplosion0{i}.png"
    img = pygame.image.load(path.join(img_dir, filename)).convert_alpha()
    expl["player"].append(img)


shoo_s=pygame.mixer.Sound(path.join(snd_dir, "pew.wav"))
expl_sounds = []
for i in ["expl.wav", "expl2.wav"]:
    expl_sounds.append(pygame.mixer.Sound(path.join(snd_dir, "pew.wav")))
pygame.mixer.music.load(path.join(snd_dir, "frozenjam-seamlessloop.ogg"))
pygame.mixer.music.set_volume(0.35)
pygame.mixer.music.play(loops=-1)

for i in meteor_list:
    meteor_imgs.append(pygame.image.load(path.join(img_dir, i)).convert_alpha())

all_sprites = pygame.sprite.Group()
bullets = pygame.sprite.Group()
player = Player()
all_sprites.add(player)
mobs = pygame.sprite.Group()

# for i in range(10):
#     m = Mob()
#     all_sprites.add(m)
#     mobs.add(m)

running = True
Game_over=True
oops=False

background = pygame.image.load(path.join(img_dir, "starfield.png")).convert()
background_rect = background.get_rect()

def shoy():
    screen.blit(background, background_rect)
    draw_text(screen, "Нажмите на экран для старта", 30, WIN_W/2, WIN_H/2)
    pygame.display.update()
    waiting=True
    while waiting:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                global running
                waiting=False
                running = False
            if event.type==pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    waiting=False

while running:
    
    if Game_over:
        shoy()
        Game_over=False
        all_sprites = pygame.sprite.Group()
        bullets = pygame.sprite.Group()
        player = Player()
        all_sprites.add(player)
        mobs = pygame.sprite.Group()

        for i in range(10):
            m = Mob()
            all_sprites.add(m)
            mobs.add(m) 
        score=0
        oops=False
    
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.shoot()

    all_sprites.update()
    hits = pygame.sprite.spritecollide(player, mobs, False, pygame.sprite.collide_circle)
    for hit in hits:
        player.shield -= int(hit.radius/2)
        newmob()
        expls = Explosion(hit.rect.center, 'sm')
        all_sprites.add(expls)
        if player.shield <= 0:
            if oops==False:
                oops=True
                death_explosion = Explosion(player.rect.center, "player")
                all_sprites.add(death_explosion)
                player.kill()
    if not player.alive() and not death_explosion.alive():
        Game_over=True
    hits = pygame.sprite.groupcollide(mobs, bullets, True, True)
    for hit in hits:
        m = Mob()
        all_sprites.add(m)
        mobs.add(m)
        score+=70-hit.radius
        random.choice(expl_sounds).play()
        expls = Explosion(hit.rect.center, "big")
        all_sprites.add(expls)
        
    
    screen.fill(Black)
    screen.blit(background, background_rect)
    
    all_sprites.draw(screen)
    
    draw_text(screen, str(score), 18, 40, 25)
    
    draw_shield_bar(screen ,325, 25, player.shield)
    
    draw_texta(screen, str(player.shield), 18, 300, 20)
    
    pygame.display.update()


pygame.quit()



