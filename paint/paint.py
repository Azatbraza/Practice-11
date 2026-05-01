import pygame
import math

def main():
    # Инициализация Pygame
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Paint - Practice 11")
    clock = pygame.time.Clock()
    
    # --- Переменные состояния ---
    radius = 30           # Размер кисти/фигур
    drawing = False       # Состояние нажатия мыши
    current_tool = 'pen'  # Текущий инструмент
    color_mode = (0, 0, 255) # Текущий цвет (по умолчанию синий)
    
    # Список для хранения всех нарисованных объектов: [тип, цвет, позиция, размер]
    objects = [] 

    while True:
        # Очистка экрана (черный фон)
        screen.fill((0, 0, 0)) 
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            
            # Обработка нажатий клавиш (Важно: используйте английскую раскладку!)
            if event.type == pygame.KEYDOWN:
                # Выбор цвета
                if event.key == pygame.K_r: color_mode = (255, 0, 0) # Red
                elif event.key == pygame.K_g: color_mode = (0, 255, 0) # Green
                elif event.key == pygame.K_b: color_mode = (0, 0, 255) # Blue
                
                # Выбор инструментов (Задание 3)
                elif event.key == pygame.K_p: current_tool = 'pen'
                elif event.key == pygame.K_e: current_tool = 'eraser'
                elif event.key == pygame.K_s: current_tool = 'square'           # Квадрат (3.1)
                elif event.key == pygame.K_t: current_tool = 'right_triangle'   # Прямоуг. треугольник (3.2)
                elif event.key == pygame.K_y: current_tool = 'equi_triangle'    # Равностор. треугольник (3.3)
                elif event.key == pygame.K_h: current_tool = 'rhombus'          # Ромб (3.4)
                
                elif event.key == pygame.K_ESCAPE: return

            # Обработка мыши
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Левая кнопка мыши
                    drawing = True
                    pos = event.pos
                    # Если ластик — рисуем черным цветом
                    active_color = (0, 0, 0) if current_tool == 'eraser' else color_mode
                    
                    # Фигуры добавляем один раз при клике (чтобы не дублировать)
                    if current_tool not in ['pen', 'eraser']:
                        objects.append([current_tool, active_color, pos, radius])

                # Изменение размера (прокрутка колесика)
                if event.button == 4: radius = min(150, radius + 2)
                if event.button == 5: radius = max(5, radius - 2)

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1: drawing = False

            if event.type == pygame.MOUSEMOTION:
                # Кисть и ластик рисуют непрерывно при движении
                if drawing and current_tool in ['pen', 'eraser']:
                    active_color = (0, 0, 0) if current_tool == 'eraser' else color_mode
                    objects.append([current_tool, active_color, event.pos, radius])

        # --- Отрисовка всех объектов из списка ---
        for obj in objects:
            tool, color, pos, sz = obj
            x, y = pos
            
            if tool in ['pen', 'eraser']:
                pygame.draw.circle(screen, color, pos, sz)
            
            elif tool == 'square': 
                # Рисуем квадрат (центр в позиции мыши)
                pygame.draw.rect(screen, color, (x - sz, y - sz, sz * 2, sz * 2))
            
            elif tool == 'right_triangle':
                # Рисуем прямоугольный треугольник
                pts = [(x, y), (x, y + sz * 2), (x + sz * 2, y)]
                pygame.draw.polygon(screen, color, pts)
            
            elif tool == 'equi_triangle':
                # Рисуем равносторонний треугольник (через высоту)
                h = sz * math.sqrt(3)
                pts = [(x, y - h/2), (x - sz, y + h/2), (x + sz, y + h/2)]
                pygame.draw.polygon(screen, color, pts)
            
            elif tool == 'rhombus':
                # Рисуем ромб (четыре точки вокруг центра)
                pts = [(x, y - sz), (x + sz, y), (x, y + sz), (x - sz, y)]
                pygame.draw.polygon(screen, color, pts)

        # Отрисовка интерфейса (текст в углу)
        font = pygame.font.SysFont("Arial", 16)
        info = f"Tool: {current_tool} | Size: {radius} | Colors: R, G, B"
        screen.blit(font.render(info, True, (255, 255, 255)), (10, 10))
        screen.blit(font.render("Keys: P(Pen), E(Eraser), S(Square), T(R-Tri), Y(E-Tri), H(Rhombus)", True, (200, 200, 200)), (10, 30))

        pygame.display.flip()
        clock.tick(60)

if __name__ == '__main__':
    main()