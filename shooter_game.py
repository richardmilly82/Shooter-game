from pygame import *
from random import *

font.init()

mixer.init()

#mixer.music.load('space.ogg')
#mixer.music.play()

window = display.set_mode((700, 500))
display.set_caption('Shooter')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))

clock = time.Clock()
FPS = 60

font = font.SysFont('Arial', 20)
score = 0
lost_enemy = 0
fall_asteroid = 0

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, x, y, speed, height, width):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (height, width))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y 

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def __init__(self, player_image, x, y, speed, height, width):
        super().__init__(player_image, x, y, speed, height, width)
        self.lives = 5
        self.bullets = sprite.Group()
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 685 - 65:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullets('bullet.png', player.rect.x + 30, player.rect.y, 10, 10, 25)
        self.bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        global lost_enemy
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = randint(-400, -100)
            self.rect.x = randint(0, 625)
            lost_enemy += 1

class Bullets(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

class Asteroids(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = randint(-400, -100)
            self.rect.x = randint(0, 625)

player = Player('rocket.png', 300, 395, 6, 70, 100)

enemies = sprite.Group()    
for i in range(5):
    enemy = Enemy('ufo.png', randint(0, 625), randint(-200, -50), randint(1, 3), 80, 50)
    enemies.add(enemy)

asteroids = sprite.Group()
for i in range(3):
    asteroid = Asteroids('asteroid.png', randint(0, 625), randint(-200, -50), randint(1, 3), 50, 50)
    asteroids.add(asteroid)


bullets_left = 5
reload = False
reload_time = 0

finish = False
game = True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if reload != True:
                    if bullets_left > 0:
                        player.fire()
                        bullets_left -= 1
                    else:
                        reload = True

    if finish != True:
        window.blit(background, (0, 0))

        asteroids.update()
        asteroids.draw(window)

        enemies.update()
        enemies.draw(window)

        player.bullets.update()
        player.bullets.draw(window)

        if reload == True:
            reload_time += 1
            seconds = 2 - reload_time // 60
            reload_text = font.render('Перезарядка:' + str(seconds), True, (255, 0, 0))
            window.blit(reload_text, (250, 200))
            if reload_time >= 120:
                reload = False
                bullets_left = 5
                reload_time = 0

        hits = sprite.groupcollide(enemies, player.bullets, True, True)
        for hit in hits:
            score += 1
            enemy = Enemy('ufo.png', randint(0, 625), randint(-500, -65), randint(1, 3), 80, 50)
            enemies.add(enemy)

        player.update()
        player.reset()
        hit = sprite.spritecollide(player, asteroids, True)
        enemy_hit = sprite.spritecollide(player, enemies, True)

        score_text = font.render('Счет:' + str(score), True, (255, 255, 255))
        window.blit(score_text, (10, 10))

        lost_text = font.render('Пропущено:' + str(lost_enemy), True, (255, 255, 255))
        window.blit(lost_text, (10, 40))

        bullets_text = font.render('Патроны:' + str(bullets_left) + '/5', True, (255, 255, 255))
        window.blit(bullets_text, (10, 450))

        if lost_enemy >= 3:
            finish = True
            lose = font.render('YOU LOSE!', True, (255, 0, 0))
            window.blit(lose, (250, 250))
        
        if score >= 10:
            finish = True
            win = font.render('YOU WIN!', True, (0, 255, 0))
            window.blit(win, (250, 250))
        
        if hit:
            player.lives -= 1
        if enemy_hit:
            player.lives -= 1
        lives_text = font.render('Жизни:' + str(player.lives), True, (255, 255, 255))
        window.blit(lives_text, (550, 10))
        if player.lives <= 0:
            finish = True
            lose = font.render('YOU LOSE!', True, (255, 0, 0))
            window.blit(lose, (250, 250))
        
    display.update()
    clock.tick(FPS)