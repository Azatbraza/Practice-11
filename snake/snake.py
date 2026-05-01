import pygame
import random
import time

# Инициализация
pygame.init()

# --- Конфигурация и цвета ---
WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20
WHITE = (255, 255, 255)
YELLOW = (255, 255, 102)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)
GOLD = (255, 215, 0) # Цвет для "тяжелой" еды

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Snake Game: Smart Food')

clock = pygame.time.Clock()
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def display_score(score, level):
    value = score_font.render(f"Score: {score}  Level: {level}", True, YELLOW)
    screen.blit(value, [10, 10])

def generate_food(snake_list):
    """
    Задание 2.1: Генерация еды с разным весом.
    Возвращает координаты, вес и время появления.
    """
    while True:
        foodx = round(random.randrange(0, WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
        foody = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
        
        if [foodx, foody] not in snake_list:
            # Шанс 20% на появление золотой еды (вес 3)
            if random.randint(1, 10) > 8:
                weight = 3
                color = GOLD
            else:
                weight = 1
                color = GREEN
            
            # Запоминаем время создания для таймера исчезновения
            spawn_time = time.time()
            return foodx, foody, weight, color, spawn_time

def gameLoop():
    game_over = False
    game_close = False

    x1, y1 = WIDTH / 2, HEIGHT / 2
    x1_change, y1_change = 0, 0

    snake_List = []
    Length_of_snake = 1
    score = 0
    level = 1
    speed = 10 

    # Создаем первую порцию еды
    foodx, foody, food_w, food_color, food_time = generate_food(snake_List)
    # Задание 2.2: Таймер жизни еды в секундах
    FOOD_LIFETIME = 5 

    while not game_over:
        while game_close:
            screen.fill(BLUE)
            msg = font_style.render("Game Over! C-Play Again or Q-Quit", True, RED)
            screen.blit(msg, [WIDTH / 6, HEIGHT / 3])
            display_score(score, level)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over, game_close = True, False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change, y1_change = -BLOCK_SIZE, 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change, y1_change = BLOCK_SIZE, 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change, x1_change = -BLOCK_SIZE, 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change, x1_change = BLOCK_SIZE, 0

        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True
        
        x1 += x1_change
        y1 += y1_change
        screen.fill(BLACK)
        
        # Задание 2.2: Проверка таймера. Если время вышло — генерируем новую еду
        if time.time() - food_time > FOOD_LIFETIME:
            foodx, foody, food_w, food_color, food_time = generate_food(snake_List)

        # Рисуем еду
        pygame.draw.rect(screen, food_color, [foodx, foody, BLOCK_SIZE, BLOCK_SIZE])
        
        snake_Head = [x1, y1]
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        for x in snake_List:
            pygame.draw.rect(screen, WHITE, [x[0], x[1], BLOCK_SIZE, BLOCK_SIZE])

        display_score(score, level)
        pygame.display.update()

        # Поедание еды
        if x1 == foodx and y1 == foody:
            # Задание 2.1: Рост змейки зависит от веса еды
            Length_of_snake += food_w
            score += food_w
            
            # Повышение уровня
            if score // 5 >= level:
                level += 1
                speed += 2
            
            # Генерация новой еды
            foodx, foody, food_w, food_color, food_time = generate_food(snake_List)

        clock.tick(speed)

    pygame.quit()
    quit()

gameLoop()