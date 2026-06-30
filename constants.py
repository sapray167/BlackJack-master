import pygame

display_width = 1000 # make the size device compatible
display_height = 700

background_color = (0,128,0)
grey = (220,220,220)
dark_grey = (169,169,169)
black = (0,0,0)
cyan = (0, 255, 255)
red = (255,0,0)
light_slate = (119,136,153)
dark_slate = (47, 79, 79)
dark_red = (255, 0, 0)
pygame.init() # initializing pygame
font = pygame.font.SysFont("Arial", 20)
textfont = pygame.font.SysFont('Comic Sans MS', 35)
game_end = pygame.font.SysFont('dejavusans', 100)
blackjack = pygame.font.SysFont('roboto', 70)


SUITS = ['C', 'S', 'H', 'D']
RANKS = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']

CARD_SIZE = (72, 96)
CARD_CENTER = (36, 48)
CARD_BACK_SIZE = (72, 96)
CARD_BACK_CENTER = (36, 48)

