from pygame import *
import pygame
from PIL import *
import sys
from random import choice
fps = 100//6
mixer.init()
#создай окно игры
window = display.set_mode((700,500))
display.set_caption("Пинг-Понг")
#задай фон сцены
forward = True
class GameSprite(sprite.Sprite):
   #конструктор класса
   def __init__(self, player_image, player_x, player_y, player_speed, size_x, size_y):
       super().__init__()
       # каждый спрайт должен хранить свойство image - изображение-
       self.image = transform.scale(image.load(player_image), (size_x, size_y))
       self.speed = player_speed
       # каждый спрайт должен хранить свойство rect - прямоугольник, в который он вписан
       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y
   def reset(self):
       window.blit(self.image, (self.rect.x, self.rect.y))
pygame.font.init()
class font():
    def __init__(self, text, x, y, size):
        self.text = text
        self.font = pygame.font.SysFont("Arial", 36)
        self.appearance = self.font.render(self.text, True, (255,255,255))
        self.rect = self.appearance.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.appearance, (self.rect.x, self.rect.y))
    def changetext(self):
        self.appearance = self.font.render(self.text, True, (255,255,255))



background = GameSprite("black.png", 0, 0, 0, 700, 500)
player1 = GameSprite("blue.png", 10, 225, 5, 10, 150)
player2 = GameSprite("red.png", 680, 225, 5, 10, 150)
score1 = 0
score2 = 0
score = font("0:0", 0,0, 14)
ball = GameSprite("white.png", 350,250 , 5, 10, 10)
balldir_x = choice([-1,1])
balldir_y = choice([-1,1])
game = True
while game:
    background.reset()
    keys = key.get_pressed()
    for e in event.get():
        if e.type == QUIT:
            game = False
    if keys[K_w] and player1.rect.y > player1.speed:
        player1.rect.y -= player1.speed
    if keys[K_s] and player1.rect.y < 340:
        player1.rect.y += player1.speed
    if keys[K_UP] and player2.rect.y > player2.speed:
        player2.rect.y -= player2.speed
    if keys[K_DOWN] and player2.rect.y < 340:
        player2.rect.y += player2.speed
    ball.rect.x = ball.rect.x + (balldir_x * ball.speed)
    ball.rect.y = ball.rect.y + (balldir_y * ball.speed)
    if ball.rect.y > 490 or ball.rect.y < ball.speed:
        balldir_y *= -1
    if ball.rect.colliderect(player1.rect) or ball.rect.colliderect(player2.rect):
        balldir_x *= -1
    if ball.rect.x > 690:
        score2 += 1
        balldir_x *= -1
        ball.rect.x = 350
        ball.rect.y = 250
    if ball.rect.x < ball.speed:
        score1 += 1
        balldir_x *= -1
        ball.rect.x = 350
        ball.rect.y = 250
    score.text = str(score1) + ":" + str(score2)
    score.changetext()
    player1.reset()
    player2.reset()
    ball.reset()
    score.reset()
    time.delay(fps)
    display.update()
