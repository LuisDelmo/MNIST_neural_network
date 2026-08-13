import pygame
import numpy as np
from model import load_model,interpret



pygame.init()

d_x,d_y = displaysize = (900,900)

screen = pygame.display.set_mode(displaysize)
clock = pygame.time.Clock()
running = True

def create_rects_canvas():
    #canvas 252
    #size 9 so it becomes 28
    canvas_size = (252,252)
    origem = (d_x // 2, d_y // 2)
    print(origem)
    start_x,start_y = (origem[0]-(canvas_size[0]/2) , origem[1]-(canvas_size[1]/2))
    print(start_x)
    size = 9

    pixels_canvas = np.zeros(shape=(28,28),dtype=object)
    pixels_values = np.zeros(shape=(28,28),dtype=int)

    for row in range(28):
        for col in range(28):
            x = start_x + (col * size)
            y = start_y + (row * size)
            pixels_canvas[row,col] = pygame.Rect(
                x,
                y,
                size,
                size
            )
            pixels_values[row,col] = 0

    return pixels_canvas,pixels_values

font = pygame.font.SysFont(None,48)
def create_button():
    font_coord = (325,700)
    guess_text = font.render('Guess number',True,'Black')
    font_rect = pygame.Rect(315,690, 250, 60)

    return font_coord,guess_text,font_rect


pixels_canvas,pixels_values = create_rects_canvas()
screen.fill('white')
drawing = False
guess = False

font_coord,guess_text,font_rect = create_button()

del_model = load_model('kokusen')

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            button_pressed = pygame.mouse.get_pressed()
            if button_pressed[0]:
                m_x,m_y = pygame.mouse.get_pos()
                if font_rect.collidepoint(m_x,m_y):
                    guess = True
                drawing = True
        elif event.type == pygame.MOUSEBUTTONUP:
            drawing = False
                
    if drawing:
        button_pressed = pygame.mouse.get_pressed()
        if button_pressed[0]:
            m_x,m_y = pygame.mouse.get_pos()
            for row in range(28):
                for col in range(28):
                    ts_rect = pixels_canvas[row,col]
                    if ts_rect.collidepoint(m_x,m_y):
                        pixels_values[row,col] = 1
                        pygame.draw.rect(screen,'grey',ts_rect)

                    

    for row in range(28):
        for col in range(28):
            ts_value = pixels_values[row,col]
            if ts_value == 0:
                pygame.draw.rect(screen,'black',pixels_canvas[row,col])

    if guess:
        x_predict = pixels_values.reshape(-1,784)
        
        number_is = interpret(del_model.predict(x_predict))
        number = font.render(f'{number_is}',True,'Green')
        guess = False
        screen.blit(number,(325,800))
        
            
    screen.blit(guess_text,font_coord)
    pygame.draw.rect(screen,'Green',font_rect,width=5)

    pygame.display.flip()
    clock.tick(60)
    


#63504 pixels
#252