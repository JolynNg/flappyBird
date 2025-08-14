import random
import sys
import pygame
from pygame.locals import *

FPS = 32
screen_width = 289
screen_height = 511
window = pygame.display.set_mode((screen_width, screen_height))
game_image = {}
game_audio_sound = {}
player = 'images/bibble_barbie.png'
background_image = 'images/barbie_background.jpeg'
pipe_image = 'images/barbie_pipe.png'

def welcome_main_screen():
    p_x = int(screen_width / 5)
    p_y = int(screen_height - game_image['player'].get_height() / 2)
    msgx = int((screen_width - game_image['message'].get_width()) / 2)
    msgy = int(screen_height * 0.13)
    b_x = 0

    while True:
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
                sys.exit()
            elif event.type == KEYDOWN and (event.key == K_SPACE or event.key == K_UP):
                return
            else:
                window.blit(game_image['background'], (0,0))
                window.blit(game_image['player'], (p_x, p_y))
                window.blit(game_image['message'], (msgx, msgy))
                window.blit(game_image['base'], (b_x, play_area))
                pygame.display.update()
                time_clock.tick(FPS)

def main_gameplay():
    score = 0
    p_x = int(screen_width / 5)
    p_y = int(screen_width / 2)
    b_x = 0

    n_pipe1 = get_Random_Pipes()
    n_pipe2 = get_Random_Pipes()

    up_pipes = [
        {'x' : screen_width + 200, 'y': n_pipe1[0]['y']},
        {'x' : screen_width + 200 + (screen_width / 2), 'y': n_pipe2[0]['y']}
    ]

    low_pipes = [
        {'x' : screen_width + 200, 'y': n_pipe1[1]['y']},
        {'x' : screen_width + 200 + (screen_width / 2), 'y': n_pipe2[1]['y']}
    ]

    pipe_Vx = -4

    p_vx = -9
    p_mvx = 10
    p_mvy = -8
    p_accuracy = 1

    p_flap_accuracy = -8
    p_flap = False

    while True:
        for event in pygame.event.get():
            if event.type == QUIT or event.type == KEYDOWN and event.key == K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN and (event.key == K_SPACE or event.key == K_UP):
                if p_y > 0:
                    p_vx = p_flap_accuracy
                    p_flap = True
                    game_audio_sound['wing'].play()

        cr_test = is_Colliding(p_x, p_y, up_pipes, low_pipes)
        if cr_test:
            return
        
        p_middle_position = p_x + game_image['player'].get_width() / 2
        for pipe in up_pipes:
            pipe_middle_position = pipe['x'] + game_image['pipe'][0].get_width() / 2
            if pipe_middle_position <= p_middle_position < pipe_middle_position + 4:
                score += 1
                print(f"Your score is {score}")
                game_audio_sound['point'].play()

        if p_vx < p_mvx and not p_flap:
            p_vx += p_accuracy

        if p_flap:
            p_flap = False
        p_height = game_image['player'].get_height()
        p_y = p_y + min(p_vx, play_area - p_y - p_height)

        for pipe_upper, pipe_lower in zip(up_pipes, low_pipes):
            pipe_upper['x'] += pipe_Vx
            pipe_lower['x'] += pipe_Vx

        if 0 < up_pipes[0]['x'] < 5:
            new_pipe = get_Random_Pipes()
            up_pipes.append(new_pipe[0])
            low_pipes.append(new_pipe[1])

        if up_pipes[0]['x'] < -game_image['pipe'][0].get_width():
            up_pipes.pop(0)
            low_pipes.pop(0)

        window.blit(game_image['background'], (0,0))

        for pipe_upper, pipe_lower in zip(up_pipes, low_pipes):
            window.blit(game_image['pipe'][0], (pipe_upper['x'], pipe_upper['y']))
            window.blit(game_image['pipe'][1], (pipe_lower['x'], pipe_lower['y']))

        window.blit(game_image['base'], (b_x, play_area))
        window.blit(game_image['player'], (p_x, p_y))

        d = [int(x) for x in list(str(score))]
        w = 0

        for digit in d:
            w += game_image['numbers'][digit].get_width()
        Xoffset = (screen_width - w) / 2

        for digit in d:
            window.blit(game_image['numbers'][digit], (Xoffset, screen_height * 0.12))
            Xoffset += game_image['numbers'][digit].get_width()

        pygame.display.update()
        time_clock.tick(FPS)

def is_Colliding(p_x, p_y, up_pipes, low_pipes):
    collision_margin_x = 12  # More relaxed horizontally
    collision_margin_y = 10  # More relaxed vertically

    player_width = game_image['player'].get_width()
    player_height = game_image['player'].get_height()
    player_rect = pygame.Rect(
        p_x + collision_margin_x,
        p_y + collision_margin_y,
        player_width - 2 * collision_margin_x,
        player_height - 2 * collision_margin_y
    )

    base_y = play_area
    if p_y + player_height >= base_y or p_y <= 0:
        game_audio_sound['hit'].play()
        return True

    for pipe in up_pipes:
        pipe_rect = pygame.Rect(
            pipe['x'],
            pipe['y'],
            game_image['pipe'][0].get_width(),
            game_image['pipe'][0].get_height()
        )
        if player_rect.colliderect(pipe_rect):
            game_audio_sound['hit'].play()
            return True

    for pipe in low_pipes:
        pipe_rect = pygame.Rect(
            pipe['x'],
            pipe['y'],
            game_image['pipe'][1].get_width(),
            game_image['pipe'][1].get_height()
        )
        if player_rect.colliderect(pipe_rect):
            game_audio_sound['hit'].play()
            return True

    return False

def get_Random_Pipes():
    pipe_height = game_image['pipe'][0].get_height()
    offset = screen_height / 3
    yes2 = offset + random.randrange(0, int(screen_height - game_image['base'].get_height() - 1.2 * offset))
    pipeX = screen_width + 10
    y1 = pipe_height - yes2 + offset
    pipe = [
        {'x' : pipeX, 'y': -y1},
        {'x' : pipeX, 'y': yes2}
    ]
    return pipe

if __name__ =="__main__":
    pygame.init()
    time_clock = pygame.time.Clock()
    pygame.display.set_caption('Flappy Bibble Game')

    game_image['numbers'] = (
        pygame.image.load('images/0.png').convert_alpha(),
        pygame.image.load('images/1.png').convert_alpha(),
        pygame.image.load('images/2.png').convert_alpha(),
        pygame.image.load('images/3.png').convert_alpha(),
        pygame.image.load('images/4.png').convert_alpha(),
        pygame.image.load('images/4.png').convert_alpha(),
        pygame.image.load('images/5.png').convert_alpha(),
        pygame.image.load('images/6.png').convert_alpha(),
        pygame.image.load('images/7.png').convert_alpha(),
        pygame.image.load('images/8.png').convert_alpha(),
        pygame.image.load('images/9.png').convert_alpha()
    )
    game_image['message'] = pygame.image.load('images/barbie_message.png').convert_alpha()
    game_image['base'] = pygame.image.load('images/barbie_base.png').convert_alpha()
    game_image['pipe'] = (pygame.transform.rotate(pygame.image.load(pipe_image).convert_alpha(), 180), 
                          pygame.image.load(pipe_image).convert_alpha())
    game_image['background'] = pygame.image.load(background_image).convert()
    game_image['player'] = pygame.image.load(player).convert_alpha()

    play_area = screen_height - game_image['base'].get_height()
    
    game_audio_sound['die'] = pygame.mixer.Sound('sounds/die.wav')
    game_audio_sound['hit'] = pygame.mixer.Sound('sounds/hit.wav')
    game_audio_sound['point'] = pygame.mixer.Sound('sounds/point.wav')
    game_audio_sound['swoosh'] = pygame.mixer.Sound('sounds/swoosh.wav')
    game_audio_sound['wing'] = pygame.mixer.Sound('sounds/wing.wav')

    pygame.mixer.music.load('sounds/theme.mp3')  
    pygame.mixer.music.play(-1)

    while True:
        welcome_main_screen()
        main_gameplay()