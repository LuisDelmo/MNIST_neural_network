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
    canvas_size = (280,280)
    origem = (d_x // 2, d_y // 2)
    print(origem)
    start_x,start_y = (origem[0]-(canvas_size[0]/2) , origem[1]-(canvas_size[1]/2))
    print(start_y)
    size = 1

    pixels_canvas = np.zeros(shape=(280,280),dtype=object)
    pixels_values = np.zeros(shape=(280,280),dtype=int)

    for row in range(280):
        for col in range(280):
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

DRAW_SIZE = 280
drawing_surface = pygame.Surface((DRAW_SIZE, DRAW_SIZE))
drawing_surface.fill("black")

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

        m_x,m_y = pygame.mouse.get_pos()
        canvas_x = m_x - 310
        canvas_y = m_y - 310

        if 0 <= canvas_x < 280 and 0 <= canvas_y < 280:
            pygame.draw.circle(
                drawing_surface,
                "white",
                (canvas_x, canvas_y),
                8
            )

    

    if guess:

        small_surface = pygame.transform.smoothscale(
                                                    drawing_surface,
                                                    (28, 28)
                                                )

        pixels = pygame.surfarray.array3d(small_surface)
        pixels = pixels[:, :, 0]
        pixels = pixels.T
        pixels_values = pixels.astype(np.float32) / 255.0
        pixels_values = pixels_values.reshape(-1,784)
        
        prediction = del_model.predict(pixels_values)
        number_is = np.argmax(prediction)

        number = font.render(f'{number_is}',True,'Green')
        guess = False
        screen.blit(number,(325,800))
    

    screen.blit(drawing_surface, (310, 310))        
    screen.blit(guess_text,font_coord)
    pygame.draw.rect(screen,'Green',font_rect,width=5)

    pygame.display.flip()
    clock.tick(60)
    


#63504 pixels
#252