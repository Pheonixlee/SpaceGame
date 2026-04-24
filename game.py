import pygame
import sys
import random
import math

pygame.init()
screen = pygame.display.set_mode((800, 600))
screen.fill((255, 255, 255))
clock = pygame.time.Clock()

# background
background_img = pygame.image.load('background.png')
# play again button
button_img = pygame.image.load('play-again.png')
buttonX = 200
buttonY = 300
button_rect = button_img.get_rect(topleft=(buttonX, buttonY))
# player
player_img = pygame.image.load('space-invaders.png')
playerX = 368
playerY = 480
playerX_change = 0
# enemy
enemy_img = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemy = 6
for i in range(num_of_enemy):
    enemy_img.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0, 735))
    enemyY.append(random.randint(50, 150))
    enemyX_change.append(4)
    enemyY_change.append(40)
# Bullet
bullet_img = pygame.image.load('bullet.png')
bulletX = 0
bulletY = playerY
bulletX_change = 0
bulletY_change = 7
bullet_state = 'ready'
# score
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10
GO_font = pygame.font.Font('freesansbold.ttf', 100)
game_over_flag = False


def show_score(x, y):
    score = font.render('Score:' + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))


def background():
    screen.blit(background_img, (0, 0))


def player(x, y):
    screen.blit(player_img, (x, y))


def enemy(x, y, i):
    screen.blit(enemy_img[i], (x, y))


def fire_bullet(x, y):
    screen.blit(bullet_img, (x + 22, y + 10))


def is_collision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt(math.pow(enemyX - bulletX, 2) + math.pow(enemyY - bulletY, 2))
    if distance < 32:
        return True
    else:
        return False


def game_over():
    overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    screen.blit(overlay, (0, 0))
    show_G_O = GO_font.render('Game Over!', True, (0, 255, 255))
    screen.blit(show_G_O, (100, 100))
    screen.blit(button_img, (buttonX, buttonY))


running = True
while running:
    background()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if game_over_flag:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    playerX = 368
                    playerX_change = 0
                    for i in range(num_of_enemy):
                        enemyX[i] = random.randint(0, 735)
                        enemyY[i] = random.randint(50, 150)
                        enemyX_change[i] = 4
                    bulletX = 0
                    bulletY = playerY
                    bullet_state = 'ready'
                    score_value = 0
                    game_over_flag = False
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    playerX_change = -5
                if event.key == pygame.K_RIGHT:
                    playerX_change = 5
                if event.key == pygame.K_SPACE:
                    if bullet_state == 'ready':
                        bulletX = playerX
                        bulletY = playerY
                        bullet_state = 'fire'
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    playerX_change = 0

    if game_over_flag:
        game_over()
        show_score(textX, textY)
        pygame.display.update()
        clock.tick(60)
        continue

    # Player Movement
    playerX += playerX_change
    if playerX >= 736:
        playerX = 736
    elif playerX <= 0:
        playerX = 0

    # Enemy Movement
    for i in range(num_of_enemy):
        enemy_bottom = enemyY[i] + enemy_img[i].get_height()
        enemy_right  = enemyX[i] + enemy_img[i].get_width()
        player_right = playerX   + player_img.get_width()
        if enemy_bottom >= playerY and enemyX[i] < player_right and enemy_right > playerX:
            game_over_flag = True
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] >= 736:
            enemyX_change[i] = -4
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] <= 0:
            enemyX_change[i] = 4
            enemyY[i] += enemyY_change[i]

        collision = is_collision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:
            bulletY = playerY
            bullet_state = 'ready'
            score_value += 1
            enemyX[i] = random.randint(0, 735)
            enemyY[i] = random.randint(50, 150)

        enemy(enemyX[i], enemyY[i], i)

    # Bullet movement
    if bullet_state == 'fire':
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change
        if bulletY <= 0:
            bulletY = playerY
            bullet_state = 'ready'

    player(playerX, playerY)
    show_score(textX, textY)
    pygame.display.update()
    clock.tick(60)
