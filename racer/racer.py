import pygame, sys
from pygame.locals import *
import random, time

# Инициализация
pygame.init()

# Константы
FPS = 60
FramePerSec = pygame.time.Clock()

# Цвета
BLUE  = (0, 0, 255)
RED   = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GOLD  = (255, 215, 0)
SILVER = (192, 192, 192)
GREEN = (0, 255, 0)
CYAN  = (0, 255, 255) # Цвет для Нитро

# Переменные игры
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5
BASE_SPEED = 5 # Запоминаем базовую скорость для возврата после Нитро
SCORE = 0
COIN_SCORE = 0
N_LIMIT = 5

# Переменные для Нитро
nitro_active = False
nitro_start_time = 0
NITRO_DURATION = 3 # 3 секунды

# Шрифты
font_small = pygame.font.SysFont("Verdana", 20)
game_over_font = pygame.font.SysFont("Verdana", 60)

DISPLAYSURF = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Racer - NFS Nitro Mode")

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.Surface((40, 70))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH-40), 0)

    def move(self):
        global SCORE
        self.rect.move_ip(0, SPEED)
        if (self.rect.top > 600):
            SCORE += 1
            self.rect.top = 0
            self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)

class Coin(pygame.sprite.Sprite):
    def __init__(self, enemy):
        super().__init__()
        self.enemy = enemy 
        self.weight = 1
        self.image = pygame.Surface((30, 30))
        self.rect = self.image.get_rect()
        self.spawn()

    def spawn(self):
        if random.randint(1, 10) > 8:
            self.weight = 5
            self.image.fill(GOLD)
        else:
            self.weight = 1
            self.image.fill(SILVER)

        while True:
            new_x = random.randint(40, SCREEN_WIDTH - 40)
            self.rect.center = (new_x, 0)
            self.rect.top = 0
            if not self.rect.colliderect(self.enemy.rect):
                break

    def move(self):
        self.rect.move_ip(0, SPEED)
        if (self.rect.top > 600):
            self.spawn()

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.Surface((40, 70))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)
       
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        move_speed = 10 if nitro_active else 5 # Игрок тоже двигается быстрее при Нитро
        if self.rect.left > 0:
            if pressed_keys[K_LEFT]:
                self.rect.move_ip(-move_speed, 0)
        if self.rect.right < SCREEN_WIDTH:        
            if pressed_keys[K_RIGHT]:
                self.rect.move_ip(move_speed, 0)

# Создание объектов
E1 = Enemy()
P1 = Player()
C1 = Coin(E1)

all_sprites = pygame.sprite.Group([P1, E1, C1])
enemies = pygame.sprite.Group([E1])
coins = pygame.sprite.Group([C1])

last_coin_threshold = 0

while True:
    current_time = time.time()

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        
        # Активация Нитро на кнопку N
        if event.type == KEYDOWN:
            if event.key == K_n and not nitro_active:
                nitro_active = True
                nitro_start_time = current_time
                BASE_SPEED = SPEED # Запоминаем скорость, которая была
                SPEED += 7         # Резко ускоряемся
                P1.image.fill(CYAN) # Меняем цвет игрока для эффекта

    # Проверка: пора ли выключать Нитро?
    if nitro_active and (current_time - nitro_start_time > NITRO_DURATION):
        nitro_active = False
        SPEED = BASE_SPEED  # Возвращаем к нормальной скорости
        P1.image.fill(BLUE)  # Возвращаем обычный цвет

    DISPLAYSURF.fill(WHITE)
    
    # Индикатор прогресса монет (как просили раньше)
    progress = COIN_SCORE % N_LIMIT
    bar_width = (progress / N_LIMIT) * SCREEN_WIDTH
    pygame.draw.rect(DISPLAYSURF, SILVER, (0, 0, SCREEN_WIDTH, 10))
    pygame.draw.rect(DISPLAYSURF, GREEN, (0, 0, bar_width, 10))

    # Если работает Нитро — показываем полоску времени действия
    if nitro_active:
        time_left = NITRO_DURATION - (current_time - nitro_start_time)
        nitro_bar = (time_left / NITRO_DURATION) * SCREEN_WIDTH
        pygame.draw.rect(DISPLAYSURF, CYAN, (0, 10, nitro_bar, 5))

    # Отрисовка
    scores = font_small.render(f"Score: {SCORE}", True, BLACK)
    coin_text = font_small.render(f"Coins: {COIN_SCORE}", True, BLACK)
    speed_status = "NITRO!" if nitro_active else f"Speed: {round(SPEED, 1)}"
    
    DISPLAYSURF.blit(scores, (10, 20))
    DISPLAYSURF.blit(coin_text, (SCREEN_WIDTH - 110, 20))
    DISPLAYSURF.blit(font_small.render(speed_status, True, CYAN if nitro_active else BLUE), (10, 45))

    for entity in all_sprites:
        DISPLAYSURF.blit(entity.image, entity.rect)
        entity.move()

    # Сбор монет и автоматическое ускорение (Задание 1.2)
    if pygame.sprite.spritecollideany(P1, coins):
        COIN_SCORE += C1.weight
        if COIN_SCORE // N_LIMIT > last_coin_threshold:
            # Увеличиваем базовую скорость, чтобы после нитро она сохранилась
            if nitro_active:
                BASE_SPEED += 1.0
            else:
                SPEED += 1.0
            last_coin_threshold = COIN_SCORE // N_LIMIT
        C1.spawn()

    # Столкновение
    if pygame.sprite.spritecollideany(P1, enemies):
        DISPLAYSURF.fill(RED)
        msg = game_over_font.render("GAME OVER", True, BLACK)
        DISPLAYSURF.blit(msg, (30, 250))
        pygame.display.update()
        time.sleep(2)
        pygame.quit()
        sys.exit()        
        
    pygame.display.update()
    FramePerSec.tick(FPS)