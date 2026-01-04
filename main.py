import pygame
import random
import time
from pygame.locals import *

#PROGRAM BY FAUZI ANTARIKSA (Ziaaantrks)
#Python Version : 3.13

# Inisialisasi pygame
pygame.init()

# Membuat layar
width, height = 500, 500
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("======GAME MOBIL SCORE By Ziaantrks=====")

# Warna
gray = (100, 100, 100)
green = (76, 208, 56)
red = (200, 0, 0)
white = (255, 255, 255)
black = (0, 0, 0)
yellow = (255, 232, 0)
blue = (0, 0, 255)
purple = (128, 0, 128)

# Pengaturan permainan
speed = 8
player_size = (40, 70)
obstacle_types = [('truk', 35, 60), ('bus', 40, 90)]
score = 0
finish_line_y = -100

# Posisi mobil pemain
player_pos = [260, 400]

# Memuat gambar mobil pemain
try:
    player_image = pygame.image.load("mobil.png")
    player_image = pygame.transform.scale(player_image, player_size)
except pygame.error as e:
    print(f"Error loading image: {e}")
    pygame.quit()

# Rintangan
obstacles = []
obstacle_timer = 0
obstacle_spawn_time = 80

# Waktu permainan
start_time = time.time()
finish_time = 20

# Garis jalan
line_height = 50
line_gap = 30
lines = [i for i in range(0, height, line_height + line_gap)]

# Font
font = pygame.font.SysFont(None, 36)

# Game loop
clock = pygame.time.Clock()
running = True
while running:
    clock.tick(120)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Input keyboard
    keys = pygame.key.get_pressed()
    if keys[K_LEFT] and player_pos[0] > 110:
        player_pos[0] -= 5
    if keys[K_RIGHT] and player_pos[0] < 350 - player_size[0]:
        player_pos[0] += 5

    # Mengisi latar belakang
    screen.fill(green)
    pygame.draw.rect(screen, gray, (100, 0, 300, height))
    pygame.draw.rect(screen, black, (95, 0, 5, height))
    pygame.draw.rect(screen, black, (400, 0, 5, height))

    for i in range(len(lines)):
        lines[i] += speed
        if lines[i] > height:
            lines[i] = -line_height
        pygame.draw.rect(screen, white, (250, lines[i], 10, line_height))

    # Rintangan
    if obstacle_timer >= obstacle_spawn_time:
        obstacle_type, obstacle_width, obstacle_height = random.choice(obstacle_types)
        obstacle_x = random.randint(120, 330 - obstacle_width)
        obstacles.append([obstacle_type, obstacle_x, -obstacle_height, obstacle_width, obstacle_height])
        obstacle_timer = 0
    obstacle_timer += 1

    # Update posisi rintangan
    for obstacle in obstacles[:]:
        obstacle[2] += speed
        if obstacle[2] > height:
            obstacles.remove(obstacle)
            score += 1

    # Tabrakan
    for obstacle in obstacles:
        obstacle_type, obstacle_x, obstacle_y, obstacle_width, obstacle_height = obstacle
        if (player_pos[0] < obstacle_x + obstacle_width and
            player_pos[0] + player_size[0] > obstacle_x and
            player_pos[1] < obstacle_y + obstacle_height and
            player_pos[1] + player_size[1] > obstacle_y):
            print("Game Over! Your score:", score)
            running = False

    for obstacle in obstacles:
        obstacle_type, obstacle_x, obstacle_y, obstacle_width, obstacle_height = obstacle
        if obstacle_type == 'truk':
            pygame.draw.rect(screen, purple, (obstacle_x, obstacle_y, obstacle_width, obstacle_height))
        elif obstacle_type == 'bus':
            pygame.draw.rect(screen, blue, (obstacle_x, obstacle_y, obstacle_width, obstacle_height))

    screen.blit(player_image, player_pos)

    # Garis finish
    elapsed_time = time.time() - start_time
    if elapsed_time >= finish_time:
        finish_line_y += speed * 2
        pygame.draw.rect(screen, yellow, (100, finish_line_y, 300, 10))
        if player_pos[1] < finish_line_y:
            print("Congratulations! You've reached the finish line! Your score:", score)
            running = False

    # Menampilkan waktu
    remaining_time = max(0, finish_time - elapsed_time)
    time_text = font.render(f"Time to Finish: {int(remaining_time)}s", True, white)
    screen.blit(time_text, (10, 10))

    pygame.display.update()

pygame.quit()
